class User:
    def __init__(self, name):
        self.name = name
        self.is_logged_in = False


def is_authenticated(func):
    def wrapper(*args, **kwargs):
        # First check if 'user' was passed by keyword: e.g., create_blog_post(user=u)
        # Otherwise grab the first positional argument: e.g., create_blog_post(u)
        user = kwargs.get("user") or args[0]

        if user.is_logged_in:
            # return passes back whatever the original function returns (good habit!)
            return func(*args, **kwargs)
        else:
            print(f"Blocked: {user.name} must log in to do that.")

    return wrapper


# Function 1: takes 1 argument (user)
@is_authenticated # same as writing: view_profile = is_authenticated(view_profile)
def view_profile(user):
    print(f"Showing {user.name}'s profile.")


# Function 2: takes 2 arguments (user and title)
@is_authenticated
def create_blog_post(user, title):
    print(f"Published '{title}' by {user.name}.")


# --- Testing different calling styles ---

# WE CREATED A USER OBJECT CONTAINING THE NAME OF THE USER.
u = User("Anurag")

# Not logged in yet
view_profile(u)                                    # positional -> args = (u,)
create_blog_post(user=u, title="My First Post")    # keyword    -> kwargs = {'user': u, 'title': 'My First Post'}

# Log in and try again
u.is_logged_in = True # WE CHANGED THE VALUE OF THE ATTRIBUTE IS_LOGGED_IN TO TRUE.
view_profile(u)
create_blog_post(u, title="My First Post")         # mixed      -> args = (u,), kwargs = {'title': 'My First Post'}