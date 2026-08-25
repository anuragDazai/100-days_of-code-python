# The raise keyword is used to manually trigger an exception. we can raise our own errors in the code

try:
	raise Exception("It's any error that you want.")
except:
	print('An Error Occurred.')
finally:
	raise TypeError("This error is raised for testing purpose")