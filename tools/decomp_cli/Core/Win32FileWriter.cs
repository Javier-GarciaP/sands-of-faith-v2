using System;
using System.Globalization;
using System.IO;
using System.Text;

namespace Decomp.Core
{
    public class Win32FileWriter
    {
        private readonly StringBuilder _sb;
        private readonly string _fileName;

        private static readonly CultureInfo FormatProvider = CultureInfo.GetCultureInfo("en-US");
        private static readonly UTF8Encoding Utf8NoBom = new UTF8Encoding(false);

        private static string NormalizePath(string path) =>
            path.Replace('\\', Path.DirectorySeparatorChar);

        public Win32FileWriter(string s)
        {
            _fileName = NormalizePath(s);
            _sb = new StringBuilder(2048);
        }

        public void Write(char value) => _sb.Append(value);
        public void Write(char[] buffer) => _sb.Append(buffer);
        public void Write(string value) => _sb.Append(value);
        public void Write(bool value) => Write(value ? "True" : "False");
        public void Write(int value) => Write(value.ToString(FormatProvider));
        public void Write(uint value) => Write(value.ToString(FormatProvider));
        public void Write(long value) => Write(value.ToString(FormatProvider));
        public void Write(ulong value) => Write(value.ToString(FormatProvider));
        public void Write(float value) => Write(value.ToString(FormatProvider));
        public void Write(double value) => Write(value.ToString(FormatProvider));
        public void Write(decimal value) => Write(value.ToString(FormatProvider));

        public void Write(object value)
        {
            if (value == null) return;
            var f = value as IFormattable;
            Write(f?.ToString(null, FormatProvider) ?? value.ToString());
        }

        public void Write(string format, params object[] arg) =>
            Write(arg == null ? format : string.Format(FormatProvider, format, arg));

        public void WriteLine() => _sb.Append('\n');

        public void WriteLine(char value) { Write(value); WriteLine(); }
        public void WriteLine(char[] buffer) { Write(buffer); WriteLine(); }
        public void WriteLine(bool value) { Write(value); WriteLine(); }
        public void WriteLine(int value) { Write(value); WriteLine(); }
        public void WriteLine(uint value) { Write(value); WriteLine(); }
        public void WriteLine(long value) { Write(value); WriteLine(); }
        public void WriteLine(ulong value) { Write(value); WriteLine(); }
        public void WriteLine(float value) { Write(value); WriteLine(); }
        public void WriteLine(double value) { Write(value); WriteLine(); }
        public void WriteLine(decimal value) { Write(value); WriteLine(); }
        public void WriteLine(string value) { Write(value); WriteLine(); }
        public void WriteLine(object value) { Write(value); WriteLine(); }

        public void WriteLine(string format, params object[] arg) =>
            WriteLine(arg == null ? format : string.Format(FormatProvider, format, arg));

        public void Close() => WriteAllText(_fileName, _sb.ToString());

        public static void WriteAllText(string fileName, string data)
        {
            var normalized = NormalizePath(fileName);
            var dir = Path.GetDirectoryName(normalized);
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
            File.WriteAllText(normalized, data ?? "", Utf8NoBom);
        }
    }
}
