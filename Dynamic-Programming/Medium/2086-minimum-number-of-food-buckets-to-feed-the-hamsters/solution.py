class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        
        total = 0
        prev = False
        i = 0

        while i < len(hamsters):

            if hamsters[i] == 'H' and not prev:
                if i != len(hamsters) - 1 and hamsters[i + 1] == '.':
                    prev = True
                    total += 1
                    i += 1
                elif i != 0 and hamsters[i - 1] == '.':
                    total += 1
                else:
                    return -1
                i += 1
            
            else:
                prev = False
                i += 1

        return total
