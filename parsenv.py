"""16.12.2026"""
# Custom config file - \".scf\"

class Scf:
    """A class to implement \".scf\" files."""

    @staticmethod
    def _load_scf(file):
        """
        Loads a .scf

        Args:
            file: The .scf file.
        """
        # This is so that people can't use the OS module by importing this.
        from os.path import isfile  # pylint: disable=import-outside-toplevel

        if not isfile(file):
            raise FileNotFoundError(f'File "{file}" doesn\'t exist.')

        def syntax_error(msg, ln):
            raise SyntaxError(f"[Line {ln}] {msg}")

        with open(file, "r", encoding="utf-8") as f:
            lines = f.readlines()

        variables = {}
        for idx, line in enumerate(lines, start=1):
            if line.strip().startswith("#") or not line.strip():
                continue

            if "#" in line:
                line = line[: line.index("#")].rstrip()

            quotes = line.count('"') - line.count('\\"')
            if quotes % 2 != 0 and quotes > 0:
                syntax_error('Found non-closed quote. (")', idx)

            quotes = line.count("'") - line.count("\\'")
            if quotes % 2 != 0 and quotes > 0:
                syntax_error("Found non-closed quote. (')", idx)

            line_split = line.partition("=")
            if len(line_split) != 3:
                syntax_error('More than one assignment operator "=" found.', idx)

            var = line_split[0]
            val = line_split[-1].split("#")[0].rstrip()

            if var in variables:
                syntax_error(f'More than 1 "{var}" exists after declaration.', idx)

            escape_sq = {
                "\\\\": "\\",
                "\\n": "\n",
                "\\b": "\b",
                "\\t": "\t",
                "\\v": "\v",
                "\\'": "'",
                '\\"': '"',
                "\\f": "\f",
                "\\0": "\0",
            }
            for k, v in escape_sq.items():
                val = val.replace(k, v)
            if "\\" in val:
                start = val.index("\\")
                syntax_error(
                    f'Invalid escape sequence, "{val[start]+val[start+1]}".', idx
                )

            if "%" in val:
                if val.count("%") % 2 != 0:
                    syntax_error("Found non-closed formatter. (%)", idx)
                start = 0
                while True:
                    if "%" not in val[start:]:
                        break
                    start = val.index("%", start)
                    end = val.index("%", start+1)
                    fmt_piece = variables[val[start+1:end]].removeprefix("\"").removesuffix("\"")
                    val = val[:start]+fmt_piece+val[end+1:]

                    start = end+1
            variables[var] = val

        return variables

    def __init__(self, filenm):
        self.filenm = filenm
        self.scf_kv = self._load_scf(filenm)

    def __getitem__(self, key):
        return self.scf_kv.get(key)

    def __str__(self):
        max_len_k = max(map(len, (self.scf_kv)))
        return "\n".join(f"{k:<{max_len_k}} = {v:<1}" for k, v in self.scf_kv.items())


def main():
    """The main function."""
    my_scf = Scf("parsenv.scf")
    print(my_scf)


if __name__ == "__main__":
    main()
