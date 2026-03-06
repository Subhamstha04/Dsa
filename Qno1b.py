def word_break_sentences(s, wordDict):
    word_set = set(wordDict)
    memo = {}
    
    def backtrack(start):
        if start == len(s):
            return [[]]  # Base case: valid empty segmentation
        
        if start in memo:
            return memo[start]
        
        results = []
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word in word_set:
                for sub_sentence in backtrack(end):
                    results.append([word] + sub_sentence)
        
        memo[start] = results
        return results
    
    sentences = backtrack(0)
    return [' '.join(sentence) for sentence in sentences]

# Test Example 1
print(word_break_sentences("nepaltrekkingguide", ["nepal", "trekking", "guide", "nepaltrekking"]))
# Output: ['nepal trekking guide', 'nepaltrekking guide']

# Test Example 2
print(word_break_sentences("visitkathmandunepal", ["visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"]))
# Output: ['visit kathmandu nepal', 'visitkathmandu nepal', 'visit kathmandunepal']

# Test Example 3
print(word_break_sentences("everesthikingtrail", ["everest", "hiking", "trek"]))
# Output: []