import time
current_time = time.time()
print(current_time) # seconds since Jan 1st, 1970 

# Write your code below 👇

def speed_calc_decorator(function):
  def wrapper_function():
    start_time = time.time()
    function() # we execute the function after we start the timer
    end_time = time.time()
    run_time = end_time - start_time # now we calculate the difference between the start and end time.
    print(f"Run time: {run_time:.2f} seconds")
  return wrapper_function


@speed_calc_decorator # same as writing: slow_function = speed_calc_decorator(slow_function).
def fast_function():
  for i in range(1000000):
    i * i
        
@speed_calc_decorator
def slow_function():
  for i in range(10000000):
    i * i

print("Now calling the fast function:")
fast_function()
print("\nNow calling the slow function:")
slow_function()