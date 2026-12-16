# Task 1 - Bug hunt (10 points)
#
# The campus parking office classifies each stay by its total duration.
#   1 to 30 minutes    -> Quick
#   31 to 180 minutes  -> Standard
#   181 minutes or more -> Extended
#
# The program reads one positive whole number of minutes. It should print
# just one label. For example, 95 minutes should print Standard.
#
# Some parking stays receive the wrong label. Run the tests, find the
# mistake in the conditions and fix it. Explain the cause of the error
# in your commit message. This label does not affect the parking fee.

minutes = int(input())

if minutes <= 30:
    print("Quick")
elif minutes <= 180:
    print("Standard")
else:
    print("Extended")
