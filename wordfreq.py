import sys
from pathlib import Path
def main() :
    # print(sys.argv)
    text = Path(sys.argv[1]).read_text(encoding="utf-8");
    words = text.split()   ;
    cleand = []
    for word in words : # 格式化
        word = word.lower().strip(",.`")
        if word != '' :
            cleand.append(word)
    
    counts = {}
    for word in cleand : # 统计次数
        counts[word] = counts.get(word, 0) + 1
    sorted_word = sorted(counts.items(), key= lambda item: item[1], reverse=True)

    # ouput
    for word, times in sorted_word :
        print(f"{word} : {times}")

if __name__ == "__main__" :
    main()
