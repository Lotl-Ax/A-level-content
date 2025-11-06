'''
Variables defined inside a function are local to that function.

To modify a global variable inside a function, use the global keyword.

If a local variable has the same name as a global one, the local variable takes precedence within the function’s scope.
'''

x = 7				# declared outside function, so it is global
print("Outside the function, x =", x)

def check():

	global x		# refer to the global variable inside the function
	#x = 5			# overrides global scope
	
	if x < 10:
		print("Less than, x = ", x)
		x = x + 1		# change the global variable inside local function
	else:
		print("Not less than, x = ", x)

#end def



# main here
check()
check()
check()
check()
check()
check()


print("Outside the function, x =", x)