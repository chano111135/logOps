# a =18
# b =16
#
# # ==,!=, >, <, >=, <=
#
# # take 2 things and return True or False
#
# print(a>b)
#
# # Logical Operators
# # Not Operator [not] : Reverses the boolean value. So True becomes False
# # and False becomes True.
#
# is_raining = bool(intout("is it raining?: leave blank for false. type anything for true: "))
#
# is_not_raining = not is_raining
#
# print(f" is it not raining: {is_not_raining}")
#
# # and operator [and] : operate on 2 boolean values. only true if both values are true.
# #otherwise false.
#
# #and operator truth table
# #       a       b       a and b
# #       t       t       t
# #       t       f       f
# #       f       t      f
# #       f       f       f
# # sort of like multiplying where  is t and 0 is f
#
# is_raining = False
# is_sunny = true
#
# is_rainbow = is_raining and is_sunny # t and t = t
# print(f"there is a rainbow: {is_rainbow}")
#
# # or otherwise [or] : operates on 2 boolean values. only false if both values are false
# # otherwise true
#
# # or operator truth table
# #       a       b       a or b
# #       t       t       t
# #       t       f       t
# #       F       T       T
# #       F       F       F
#
# has_good_grades = true
# over_18 = trued
#
# discount = over_18 or has_good_grades
# print(f"there is a discount: {discount}")
#
# # [not} truth table
# #       a       not a
# #       a       f
# #       f       t

print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()

temperature = 80
is_raining = False
is_snowing = False
if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("Wear a heavy coat and boots!")
    else:
        print("Dress comfortably!")