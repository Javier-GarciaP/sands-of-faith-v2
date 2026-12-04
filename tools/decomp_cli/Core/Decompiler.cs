using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Threading;
using Decomp.Core.Operators;

namespace Decomp.Core
{
    public static class Decompiler
    {
        public static int DecompileModule(string inputPath, string outputPath, Mode mode = Mode.WarbandScriptEnhancer450, bool generateIds = true)
        {
            Thread.CurrentThread.CurrentCulture = CultureInfo.GetCultureInfo("en-US");
            Thread.CurrentThread.CurrentUICulture = CultureInfo.GetCultureInfo("en-US");

            var sw = Stopwatch.StartNew();

            Common.InputPath = inputPath.TrimEnd('/', '\\');
            Common.OutputPath = outputPath.TrimEnd('/', '\\');
            Common.SelectedMode = mode;
            Common.NeedId = generateIds;

            if (!Directory.Exists(Common.InputPath))
            {
                Console.Error.WriteLine($"Error: input directory not found: {Common.InputPath}");
                return 1;
            }

            Directory.CreateDirectory(Common.OutputPath);

            try
            {
                Console.WriteLine($"Initializing module data from {Common.InputPath}...");
                InitializeOpCodes();
                InitializeModuleData();
                Console.WriteLine($"Initialization complete ({sw.ElapsedMilliseconds} ms)");

                ProcessFullModule();
                Console.WriteLine($"Decompilation complete ({sw.ElapsedMilliseconds} ms)");
                return 0;
            }
            catch (Exception ex)
            {
                Console.Error.WriteLine($"Fatal error: {ex.Message}");
                Console.Error.WriteLine(ex.StackTrace);
                return 1;
            }
        }

        private static void InitializeOpCodes()
        {
            var opCodes = new Dictionary<int, Operator>();
            var operators = Operator.GetCollection(Common.SelectedMode);
            foreach (var op in operators) opCodes[op.Code] = op;
            Common.Operators = opCodes;
        }

        private static void InitializeModuleData()
        {
            Common.Procedures = Scripts.Initialize();
            Common.QuickStrings = QuickStrings.Initialize();
            Common.Strings = Strings.Initialize();

            var itemsPath = Path.Combine(Common.InputPath, "item_kinds1.txt");
            Common.Items = Text.GetFirstStringFromFile(itemsPath) == "itemsfile version 2"
                ? Vanilla.Items.GetIdFromFile(itemsPath) : Items.Initialize();

            var troopsPath = Path.Combine(Common.InputPath, "troops.txt");
            Common.Troops = Text.GetFirstStringFromFile(troopsPath) == "troopsfile version 1"
                ? Vanilla.Troops.GetIdFromFile(troopsPath)
                : (Common.SelectedMode == Mode.Caribbean ? Caribbean.Troops.Initialize() : Troops.Initialize());

            Common.Factions = Factions.Initialize();
            Common.Quests = Quests.Initialize();
            Common.PTemps = PartyTemplates.Initialize();
            Common.Parties = Parties.Initialize();
            Common.Menus = Menus.Initialize();
            Common.Sounds = Sounds.Initialize();
            Common.Skills = Skills.Initialize();
            Common.Meshes = Meshes.Initialize();
            Common.Variables = Scripts.InitializeVariables();
            Common.DialogStates = Dialogs.Initialize();
            Common.Scenes = Scenes.Initialize();
            Common.MissionTemplates = MissionTemplates.Initialize();
            Common.ParticleSystems = ParticleSystems.Initialize();
            Common.SceneProps = SceneProps.Initialize();
            Common.MapIcons = MapIcons.Initialize();
            Common.Presentations = Presentations.Initialize();
            Common.Tableaus = TableauMaterials.Initialize();

            var actionsPath = Path.Combine(Common.InputPath, "actions.txt");
            Common.Animations = Common.IsVanillaMode
                ? Vanilla.Animations.GetIdFromFile(actionsPath) : Animations.Initialize();

            Common.Music = Music.Initialize();
            Common.Skins = Common.SelectedMode == Mode.Caribbean
                ? Caribbean.Skins.Initialize() : Skins.Initialize();
            Common.InfoPages = InfoPages.Initialize();
        }

        private static void ProcessFile(string strFileName)
        {
            var fullPath = Path.Combine(Common.InputPath, strFileName);
            if (!File.Exists(fullPath))
            {
                Console.Error.WriteLine($"Warning: file not found: {fullPath}");
                return;
            }

            var sw = Stopwatch.StartNew();
            var fInput = new Text(fullPath);
            var strFirstString = fInput.GetString();
            if (strFirstString == null)
            {
                Console.Error.WriteLine($"Warning: empty or unknown file: {strFileName}");
                return;
            }
            var bFirstNumber = int.TryParse(strFirstString, out _);
            fInput.Close();

            if (strFirstString == "scriptsfile version 1") Scripts.Decompile();
            else if (strFirstString == "triggersfile version 1") Triggers.Decompile();
            else if (strFirstString == "simple_triggers_file version 1") SimpleTriggers.Decompile();
            else if (strFirstString == "dialogsfile version 2") Dialogs.Decompile();
            else if (strFirstString == "dialogsfile version 1") Vanilla.Dialogs.Decompile();
            else if (strFirstString == "menusfile version 1") Menus.Decompile();
            else if (strFirstString == "factionsfile version 1") Factions.Decompile();
            else if (strFirstString == "infopagesfile version 1") InfoPages.Decompile();
            else if (strFirstString == "itemsfile version 3") Items.Decompile();
            else if (strFirstString == "itemsfile version 2") Vanilla.Items.Decompile();
            else if (strFirstString == "map_icons_file version 1") MapIcons.Decompile();
            else if (strFirstString == "missionsfile version 1") MissionTemplates.Decompile();
            else if (strFirstString == "particle_systemsfile version 1") ParticleSystems.Decompile();
            else if (strFirstString == "partiesfile version 1") Parties.Decompile();
            else if (strFirstString == "partytemplatesfile version 1") PartyTemplates.Decompile();
            else if (strFirstString == "postfx_paramsfile version 1") Postfx.Decompile();
            else if (strFirstString == "presentationsfile version 1") Presentations.Decompile();
            else if (strFirstString == "questsfile version 1") Quests.Decompile();
            else if (strFirstString == "scene_propsfile version 1") SceneProps.Decompile();
            else if (strFirstString == "scenesfile version 1") Scenes.Decompile();
            else if (strFirstString == "skins_file version 1" && Common.SelectedMode == Mode.Caribbean) Caribbean.Skins.Decompile();
            else if (strFirstString == "skins_file version 1") Skins.Decompile();
            else if (strFirstString == "soundsfile version 3") Sounds.Decompile();
            else if (strFirstString == "soundsfile version 2") Vanilla.Sounds.Decompile();
            else if (strFirstString == "stringsfile version 1") Strings.Decompile();
            else if (strFirstString == "troopsfile version 2" && Common.SelectedMode == Mode.Caribbean) Caribbean.Troops.Decompile();
            else if (strFirstString == "troopsfile version 2") Troops.Decompile();
            else if (strFirstString == "troopsfile version 1") Vanilla.Troops.Decompile();
            else if (bFirstNumber && strFileName == "tableau_materials.txt") TableauMaterials.Decompile();
            else if (bFirstNumber && strFileName == "skills.txt") Skills.Decompile();
            else if (bFirstNumber && strFileName == "music.txt") Music.Decompile();
            else if (bFirstNumber && strFileName == "actions.txt")
            {
                if (Common.IsVanillaMode) Vanilla.Animations.Decompile();
                else Animations.Decompile();
            }
            else if (bFirstNumber && strFileName == "meshes.txt") Meshes.Decompile();
            else if (bFirstNumber && strFileName == "flora_kinds.txt") Flora.Decompile();
            else if (strFileName == "ground_specs.txt") GroundSpecs.Decompile();
            else if (bFirstNumber && strFileName == "skyboxes.txt") Skyboxes.Decompile();
            else Console.Error.WriteLine($"Warning: unknown format for {strFileName}");

            Console.WriteLine($"  {strFileName,-28} ({sw.ElapsedMilliseconds} ms)");
        }

        private static void ProcessFullModule()
        {
            File.Copy(
                Path.Combine(Common.InputPath, "variables.txt"),
                Path.Combine(Common.OutputPath, "variables.txt"),
                true);

            if (!Common.IsVanillaMode)
                Win32FileWriter.WriteAllText(Path.Combine(Common.OutputPath, "module_constants.py"), Header.Standard + Common.ModuleConstantsText);
            else
                Win32FileWriter.WriteAllText(Path.Combine(Common.OutputPath, "module_constants.py"), Header.Standard + Common.ModuleConstantsVanillaText);

            string[] strModFiles =
            {
                "actions.txt", "conversation.txt", "factions.txt", "info_pages.txt", "item_kinds1.txt", "map_icons.txt",
                "menus.txt", "meshes.txt", "mission_templates.txt", "music.txt", "particle_systems.txt", "parties.txt",
                "party_templates.txt", "postfx.txt", "presentations.txt", "quests.txt", "scene_props.txt", "scenes.txt",
                "scripts.txt", "simple_triggers.txt", "skills.txt", "skins.txt", "sounds.txt", "strings.txt",
                "tableau_materials.txt", "triggers.txt", "troops.txt"
            };
            string[] strModDataFiles = { "flora_kinds.txt", "ground_specs.txt", "skyboxes.txt" };

            foreach (var strModFile in strModFiles.Where(f => !(Common.IsVanillaMode && (f == "info_pages.txt" || f == "postfx.txt"))))
                ProcessFile(strModFile);

            var dataPath = Path.Combine(Common.InputPath, "Data");
            if (Directory.Exists(dataPath))
            {
                var savedInput = Common.InputPath;
                Common.InputPath = dataPath;
                foreach (var strModDataFile in strModDataFiles.Where(f => File.Exists(Path.Combine(dataPath, f))))
                    ProcessFile(strModDataFile);
                Common.InputPath = savedInput;
            }
        }
    }
}
