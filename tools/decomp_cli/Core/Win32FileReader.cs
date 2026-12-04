using System.IO;
using System.Text;

namespace Decomp.Core
{
    public class Win32FileReader
    {
        private readonly string _content;
        private int _pos;

        private static string NormalizePath(string path) =>
            path.Replace('\\', Path.DirectorySeparatorChar);

        public Win32FileReader(string s)
        {
            var normalized = NormalizePath(s);
            // Strip UTF-8 BOM if present; keep UTF-8 decoding consistent across OSes
            _content = File.ReadAllText(normalized, new UTF8Encoding(false));
            if (_content.Length > 0 && _content[0] == '\uFEFF')
                _content = _content.Substring(1);
            _pos = 0;
        }

        public int Read()
        {
            if (_pos >= _content.Length) return -1;
            return _content[_pos++];
        }

        public int Peek() => _pos >= _content.Length ? -1 : _content[_pos];

        public string ReadLine()
        {
            if (_pos >= _content.Length) return null;

            int i = _pos;
            while (i < _content.Length)
            {
                var ch = _content[i];
                if (ch == '\r' || ch == '\n')
                {
                    var line = _content.Substring(_pos, i - _pos);
                    _pos = i + 1;
                    if (ch == '\r' && _pos < _content.Length && _content[_pos] == '\n')
                        _pos++;
                    return line;
                }
                i++;
            }

            var rest = _content.Substring(_pos);
            _pos = _content.Length;
            return rest;
        }

        public void Close()
        {
        }

        public static string[] ReadAllLines(string path) =>
            File.ReadAllLines(NormalizePath(path), new UTF8Encoding(false));
    }
}
