import codecs
result = []
skips = ["https:", ".png", "```", "div"]
# 去除代码
flag_code = 0
sum = 0
with codecs.open("/Users/rh/hexo/rh_doc/docs/tools/docker/Docker可视化工具.md", "rb", 'utf-8', errors='ignore') as txtfile:
    for line in txtfile:
        flag = 0
        line = line.replace("\r", "")  # 去除\r
        line = line.replace("\n", "")  # 去除\n
        line = line.replace("## ", "")
        line = line.replace("#", "")

        if "```" in line:
            flag_code = 1 - flag_code

        if flag_code == 1:
            continue
        for skip in skips:
            if skip in line:
                flag = 1
        if flag == 1:
            continue
        if line == "":
            continue
        result.append(line)
remove = [" ", "[", "]", "<", ">", "-", "*", ".", ":"]
figue_n = 0
pure_chinese = []
for line in result:
    for rem in remove:
        line = line.replace(rem, "")
    new_line = line
    for n in line:
        if n >= "a" and n <= "z":
            figue_n += 1
            new_line = new_line.replace(n, "")
        if n >= "A" and n <= "Z":
            figue_n += 1
            new_line = new_line.replace(n, "")
    sum += len(new_line)
    pure_chinese.append(new_line)
print("总字数", sum)
print(result)
print("字母数", figue_n)
print("纯中文字数", sum - figue_n)
print(pure_chinese)

