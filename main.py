import os
import re
from tqdm import tqdm

from lang import Lang
from gen import gen_trans
from write import write_trans


def strip(x: str) -> str:
    return x.replace("\n", "").replace('"', "")


def get_langs() -> list[Lang]:
    r: list[Lang] = []
    for lang in tqdm(os.listdir("lang")):
        f = open("lang/" + lang, "r")
        fn = f.read()
        f.close()
        for s in re.findall(r'(Error|Warning|Note)<\s*("[^>]*")>', fn):
            r.append(Lang(lang, s[1]))
    return r


if __name__ == "__main__":
    langs = get_langs()

    with open("langs.csv", "w") as csv:
        for i in tqdm(langs):
            i.trans = strip(gen_trans(strip(i.ori)))
            if len(i.trans) < 10:
                i.trans = i.ori
                print("AI生成失败。保持原样。")
            csv.write(f"{i.f}\t{i.ori}\t{i.trans}\n")
            csv.flush()

    write_trans(langs)
