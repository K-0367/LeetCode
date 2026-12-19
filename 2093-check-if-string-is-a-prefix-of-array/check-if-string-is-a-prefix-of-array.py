from typing import List


class Solution:

  def isPrefixString(self, s: str, words: List[str]) -> bool:
    current_prefix = []

    for word in words:
      current_prefix.append(word)
      built = "".join(current_prefix)

      if built == s:
        return True
      # Early exit if the built string is already longer than s
      if len(built) > len(s):
        return False

    return False
