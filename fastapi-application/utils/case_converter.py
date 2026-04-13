
def camel_case_to_snake_case(input_str: str) -> str:
    """
    >>> camel_case_to_snake_case("SomeSDK")
    'some_sdk'
    >>> camel_case_to_snake_case("RServoDrive")
    'r_servo_drive'
    >>> camel_case_to_snake_case("SDKDemo")
    'sdk_demo'
    """
    chars = []
    for c_idx, char in enumerate(input_str):
        if c_idx and char.isupper():
            nxt_idx = c_idx + 1
            # idea of the flag is to separate abbreviations
            # as new words, show them in lower case
            flag = nxt_idx >= len(input_str) or input_str[nxt_idx].isupper()
            prev_char = input_str[c_idx - 1]
            if prev_char.isupper() and flag:
                pass
            else:
                chars.append("_")
        chars.append(char.lower())
    return "".join(chars)


# my_first_hardcode
# def wrap(input_str: str) -> str:
#     result = []
#     for index, value in enumerate(input_str):
#         if index == 0:
#             result.append(value.lower())
#         else:
#             # print(value)
#             if value.isupper() and input_str[index-1].islower():
#
#                 result.append(f"_{value.lower()}")
#             else:
#                 if value.isupper():
#                     result.append(value.lower())
#                 else:
#                     result.append(value)
#     return "".join(result)
#
#
# def executor():
#     tests = ["SomeSDK", "RServoDrive", "SDKDemo"]
#     for i in tests:
#         yield wrap(i)
#
#
# if __name__ == '__main__':
#     ex = executor()
#     for i in ex:
#         print(i)














