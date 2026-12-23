from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        n = len(senate)
        dire = deque()
        radiant = deque()

        for i, senator in enumerate(senate):
            if senator == "R":
                radiant.append(i)
            else:
                dire.append(i)

        while radiant and dire:
            r_idx = radiant.popleft()
            d_idx = dire.popleft()

            if r_idx < d_idx:
                radiant.append(r_idx + n)
            else:
                dire.append(d_idx + n)
        
        return "Radiant" if radiant else "Dire"

if __name__ == "__main__":
    sol = Solution()

    # Usage: python3 Dota2Senate.py
    # Format: (input_senate, expected_output)
    test_cases = [
        ("RD", "Radiant"),
        ("RDD", "Dire"),
        ("DDRRR", "Dire"),
        ("R", "Radiant"),
        ("D", "Dire"),
        ("RRDDD", "Radiant"),
    ]

    for senate, expected in test_cases:
        result = sol.predictPartyVictory(senate)
        print(f"Input: {senate!r:8} | Expected: {expected:7} | Got: {result}")
        assert result == expected, f"Failed for {senate}: expected {expected}, got {result}"

    print("\nAll test cases passed!")