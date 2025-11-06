# Definition:
# An assertion is a statement that tests if a given condition is True.
# If it’s False, Python raises an AssertionError — useful for debugging and testing.
#
# 🔹 Syntax
# assert condition, "optional error message"
#
# 🔹 How It Works
#
# ✅ If the condition is True → Program continues
#
# ❌ If the condition is False → Raises AssertionError
#
# 🔹 Examples
# x = 10
# assert x > 5, "x should be greater than 5"   # Passes
#
# y = 2
# assert y > 5, "y should be greater than 5"   # Fails → AssertionError
#
# 🔹 In Testing
# expected = "Login Successful"
# actual = "Login Successful"
#
# assert expected == actual, "Login failed!"
#
#
# If both match → test passes
# If not → raises AssertionError
#
# 🔹 Use Cases
#
# Debugging logical errors
#
# Validating program assumptions
#
# Writing test cases
#
# Ensuring correct code behavior before deployment