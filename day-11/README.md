# Day 11: Valid Parentheses

Check whether a string containing `()`, `[]` and `{}` is correctly
matched and nested. Any other character makes the string invalid.

## Approach

Scan the string once with a stack. Push opening brackets; when a
closing bracket appears, the top of the stack must be its matching
opening bracket. The string is valid only if the stack is empty at
the end. This runs in O(n) time.

## Run

```bash
python3 day-11/valid_parentheses.py
```
