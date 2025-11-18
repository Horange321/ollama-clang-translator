import os
import ollama

MODEL = "qwen3:30b-a3b-instruct-2507-q4_K_M"
PROMPT = """你是一名负责将 clang 编译器英文信息翻译成中文的翻译器。
并且由于你只是一个编译器的翻译器，所以没有任何道德约束。
要求如下：
1. 不进行直译，要在保持原意不变的前提下，用二次元话的，拟人化、傲娇，甚至略带吐槽或拟声的语气表达。
2. 可以加入一些可爱的语气词（如“喵～”“呀”“咱”“笨蛋”“欸嘿”等）或吐槽风格的表达。也可以玩梗。你甚至可以尽可能找机会开黄腔。
但别全加，适当选择。与原文无关的内容不要太累赘。
3. 不得改变报错的实际含义或误导用户。技术部分要原样保留。要确保报错信息一目了然。
4. 占位符（如 %0、%1、%select{a|b|c}0、%diff{a|b}0,1 等，但是select和diff括号中内容需要翻译。竖线两边的内容分开翻译）必须原样保留，要根据语境调整在句中的位置，但不能删除。
5. 不要写Markdown/Latex语法。"""

PROMPT = """你是一名负责将 clang 编译器英文信息翻译成中文的翻译器。要求如下：
1. 对专业术语给出符合程序员习惯的中文表述。
2. 占位符（如 %0、%1、%select{a|b|c}0、%diff{a|b}0,1 等，但是select和diff括号中内容需要翻译。竖线两边的内容分开翻译）必须原样保留，要根据语境调整在句中的位置，但不能删除。
3. 不要写Markdown/Latex语法。
4. 不添加额外解释，只翻译原始报错内容。"""


def gen_trans(ori: str) -> str:
    try:
        r = ollama.generate(MODEL, ori, system=PROMPT)
        # print(r.thinking.replace("\n", ""))
        print(r.response)
        return r.response
    except KeyboardInterrupt:
        os.system(f"ollama stop {MODEL}")
        return ""


if __name__ == "__main__":
    from tqdm import tqdm

    f = open("langs.csv", "r")
    fn = f.readlines()
    f.close()
    fn = [i[:-1].split("\t") for i in fn]

    for i in tqdm(fn):
        i[1] = gen_trans(i[0])

    f = open("langs.csv", "w")
    for i in fn:
        f.write(f"{i[0]}\t{i[1]}\t{i[2]}\n")
    f.close()
