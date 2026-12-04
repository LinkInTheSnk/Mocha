import customtkinter as ctk

class ScreenManager:
    def __init__(self, root):
        self.root = root
        self.current_screen = None
        self.history = []

    def show(self, screen_class, *args, **kwargs):
        # Destroy old screen
        if self.current_screen is not None:
            self.current_screen.destroy()

        # Create new screen
        new_screen = screen_class(self.root, *args, **kwargs)
        new_screen.pack(fill="both", expand=True)
        self.current_screen = new_screen

        # Record navigation history
        self.history.append((screen_class, args, kwargs))
        print("HISTORY =", [cls.__name__ for cls,_,_ in self.history])

    def go_back(self):
        print("BACK pressed")

        if len(self.history) > 1:
            # Remove current
            self.history.pop()

            # Load previous
            screen_class, args, kwargs = self.history[-1]

            # Destroy current screen
            if self.current_screen is not None:
                self.current_screen.destroy()

            new_screen = screen_class(self.root, *args, **kwargs)
            new_screen.pack(fill="both", expand=True)
            self.current_screen = new_screen
        else:
            print("No previous screen")

    def reload_current_screen(self):
        screen_class, args, kwargs = self.history[-1]

        if self.current_screen is not None:
            self.current_screen.destroy()

        new_screen = screen_class(self.root, *args, **kwargs)
        new_screen.pack(fill="both", expand=True)
        self.current_screen = new_screen
