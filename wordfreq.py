import sys
from pathlib import Path
from typing import Tuple

class WordCounter :
    def __init__(self, path) -> None:
        self.path = path

    def read(self) :
        self.text = Path(self.path).read_text(encoding='utf-8')
        return self.text

    def words(self) :
        cleaned = []
        words = self.read().split()
        for word in words :
            word = word.lower().strip(",.`")
            if word != '' : 
                cleaned.append(word)
        return cleaned
    
    def counts(self) :
        counts = {}
        for word in self.words() :
            counts[word] = counts.get(word, 0) + 1
        sorted_word = sorted(counts.items(), key= lambda item : item[1], reverse=True)
        return sorted_word
    
    def output(self, t = 10) :
        for word, times in self.counts()[:t] :
            print(f"{word} : {times}")

def main() :
    counter = WordCounter(sys.argv[1])
    counter.output()

if __name__ == "__main__" :
    main()
