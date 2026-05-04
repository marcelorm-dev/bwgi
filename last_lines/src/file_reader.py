import io


def last_lines(file_path: str, chunk_size=io.DEFAULT_BUFFER_SIZE):

    result = []
    buffer = 0

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:

            if not line.endswith("\n"):
                line += "\n"

            if buffer + len(line.encode("utf-8")) <= chunk_size:
                buffer += len(line.encode("utf-8"))
                result.append(line)
            else:
                break

    result.reverse()

    return iter(result)
