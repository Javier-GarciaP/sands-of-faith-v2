using System;
using System.IO;
using Decomp.Core;

namespace Decomp
{
    public static class Program
    {
        public static int Main(string[] args)
        {
            if (args.Length < 2)
            {
                Console.Error.WriteLine("Usage: DecompCli <input_module_dir> <output_src_dir> [--mode warband|wse320|vanilla|caribbean] [--no-ids]");
                return 1;
            }

            var inputPath = Path.GetFullPath(args[0]);
            var outputPath = Path.GetFullPath(args[1]);
            var mode = Mode.WarbandScriptEnhancer450;
            var generateIds = true;

            for (int i = 2; i < args.Length; i++)
            {
                if (args[i] == "--no-ids")
                {
                    generateIds = false;
                }
                else if (args[i] == "--mode" && i + 1 < args.Length)
                {
                    var m = args[++i].ToLowerInvariant();
                    mode = m switch
                    {
                        "warband" or "wse450" => Mode.WarbandScriptEnhancer450,
                        "wse320" => Mode.WarbandScriptEnhancer320,
                        "vanilla" => Mode.Vanilla,
                        "caribbean" => Mode.Caribbean,
                        _ => throw new ArgumentException($"Unknown mode: {m}")
                    };
                }
                else
                {
                    Console.Error.WriteLine($"Unknown argument: {args[i]}");
                    return 1;
                }
            }

            return Decompiler.DecompileModule(inputPath, outputPath, mode, generateIds);
        }
    }
}
