

def balanced_brackets(my_string: str):
    my_string = ''.join([char for char in my_string if char in '()[]'])
    if len(my_string) == 0:
        return True
    
    # This was my original method before using .join
    # if '(' and ')' and '[' and ']' not in my_string:
    #     return True
    # if (my_string[0] == '(' or my_string[0] == '[') and (my_string[-1] != ')' and my_string[-1] != ']'):
    #     return balanced_brackets(my_string[:-1])
    # if (my_string[0] != '(' and my_string[0] != '[') and (my_string[-1] == ')' or my_string[-1] == ']'):
    #     return balanced_brackets(my_string[1:])
    
    if not (my_string[0] == '(' and my_string[-1] == ')') and not (my_string[0] == '[' and my_string[-1] == ']'):
        return False

    # remove first and last character
    return balanced_brackets(my_string[1:-1])

ok = balanced_brackets("([([])])")
print(ok)
ok = balanced_brackets("(python version [3.7]) please use this one!")
print(ok)
# this is no good, the closing bracket doesn't match
ok = balanced_brackets("(()]")
print(ok)
# different types of brackets are mismatched
ok = balanced_brackets("([bad egg)]")
print(ok)