from typing import AsyncGenerator, BinaryIO




async def read_lines_chunked(file: BinaryIO, chunk_size: int = 64 * 1024) -> AsyncGenerator[str, None]:
    """
    Асинхронно читает файл блоками и возвращает строки одну за другой
    """
    buffer = ""
    while chunk := file.read(chunk_size):
        buffer += chunk.decode("utf-8")
        lines = buffer.split("\n")
        buffer = lines.pop()
        for line in lines:
            yield line.strip()
    if buffer:
        yield buffer.strip()