from lang import Lang


def write_trans(lang: list[Lang]) -> None:
    for i in lang:
        f = open("lang/" + i.f, "r")
        fn = f.read()
        f.close()
        fn = fn.replace(i.ori, f'"{i.trans}"')
        f = open("lang/" + i.f, "w")
        fn = f.write(fn)
        f.close()


if __name__ == "__main__":
    f = open("langs.csv", "r")
    fn = f.readlines()
    f.close()

    fn = [i[:-1].split("\t") for i in fn]
    langs: list[Lang] = []
    for i in fn:
        langs.append(Lang(*i))

    write_trans(langs)
