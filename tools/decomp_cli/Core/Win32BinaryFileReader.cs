using System;
using System.IO;
using System.Text;

namespace Decomp.Core
{
    public class Win32BinaryFileReader
    {
        private readonly byte[] _buffer;
        public int Position { get; set; }

        public Win32BinaryFileReader(string s)
        {
            var normalized = s.Replace('\\', Path.DirectorySeparatorChar);
            _buffer = File.ReadAllBytes(normalized);
            Position = 0;
        }

        public sbyte ReadSingedByte() => (sbyte)_buffer[Position++];
        public byte ReadByte() => _buffer[Position++];

        public byte[] ReadBytes(int numBytes)
        {
            var bytes = new byte[numBytes];
            Buffer.BlockCopy(_buffer, Position, bytes, 0, numBytes);
            Position += numBytes;
            return bytes;
        }

        public void SkipBytes(int numBytes) => Position += numBytes;

        public short ReadInt16() { var x = BitConverter.ToInt16(_buffer, Position); Position += sizeof(short); return x; }
        public ushort ReadUInt16() { var x = BitConverter.ToUInt16(_buffer, Position); Position += sizeof(ushort); return x; }
        public int ReadInt32() { var x = BitConverter.ToInt32(_buffer, Position); Position += sizeof(int); return x; }
        public uint ReadUInt32() { var x = BitConverter.ToUInt32(_buffer, Position); Position += sizeof(uint); return x; }
        public long ReadInt64() { var x = BitConverter.ToInt64(_buffer, Position); Position += sizeof(long); return x; }
        public ulong ReadUInt64() { var x = BitConverter.ToUInt64(_buffer, Position); Position += sizeof(ulong); return x; }
        public float ReadFloat() { var x = BitConverter.ToSingle(_buffer, Position); Position += sizeof(float); return x; }
        public double ReadDouble() { var x = BitConverter.ToDouble(_buffer, Position); Position += sizeof(double); return x; }

        public string ReadAsciiString()
        {
            var length = ReadInt32();
            if (length == 0) return "";
            var s = Encoding.ASCII.GetString(_buffer, Position, length);
            Position += length;
            return s;
        }

        public void Close()
        {
        }
    }
}
