from password_generator.password_generator_engine import password_generate as generate_password

from rich.console import Console, Group
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
import questionary

console =Console()
# colors 
LAVENDER: str = "#b4befe"
BLUE: str = "#89b4fa"
TEAL: str = "#94e2d5"
GREEN: str = "#a6e3a1"
TEXT:str = "#cdd6f4"
MUTED: str = "#a6adc8"
BORDER: str = "#45475a"
RED: str = "#e78284"

#questionary styles
style = questionary.Style([
    ("qmark", f"fg:{BLUE} bold"),
    ("question", f"fg:{TEXT} bold"),
    ("answer", f"fg:{GREEN}"),
    ("pointer", f"fg:{LAVENDER} bold"),
    ("highlighted", f"fg:{LAVENDER} bold"),
    ("selected", f"fg:{GREEN}"),
    ("separator", f"fg:{BORDER}"),
    ("instruction", f"fg:{MUTED}"),
])


def pause() -> None:
    """Pause unless any key is pressed"""
    console.print(f"[italic {MUTED}]press any key to continue[/]")
    input()


def display_password_manager_home() -> None | bool:
    """Displays the password generators home and asks 
    for password type"""

    console.clear()
    console.print(
        Panel(
        Align.center(Text("Password Generator", 
                          style=f"bold {LAVENDER}")),
            title=f"[bold {BLUE}] ligh[/][bold {TEAL}]key [/]",
            padding=(1,3),
            border_style=BORDER,
        )
    )
    console.print(Align.center(
        f"[bold {MUTED}]What password type do you want?[/]"
    ))

    desired_password_type: str | bool = questionary.select(
        "Selecr your choice",
        choices= [
            questionary.Choice("Default",value=False),
            questionary.Choice("URI safe",value=True),
            questionary.Choice("Back",value="back"),
        ],
        qmark="◆",
        instruction="Navigate with ↑ ↓ and press Enter",
        pointer="➔",
        style=style
    ).ask()
    if desired_password_type == "back":
        return
    return desired_password_type



def below_length_warning(n: int) -> bool | None:
    """Warning showed when password length is low"""
    console.clear()
    console.print(
        Panel(
        Align.center(Text(f"Password length grater than {n} is recomended", style=f"bold #ed5440")), 
            title=f"[bold {BLUE}] ligh[/][bold {LAVENDER}]key [/]",
            padding=(1,3),
            border_style=RED,
            subtitle=f"[bold {RED}]Warning ![/]"
            
        )
    )
    is_sure: bool | str = questionary.select(
            "",
            choices= [
                questionary.Choice("I want to continue with current password length",value=True),
                questionary.Choice("Got it!",value=False),
                questionary.Choice("Back",value="back")
            ]
            ,qmark="◆",
        instruction="Navigate with ↑ ↓ and press Enter",
        pointer="➔",
            style=style
        ).ask()
    if is_sure == "back":
        return
    return is_sure






def ask_for_password_length() ->int | None:
    """Asks for the password length"""

    # ASk for password length
    console.clear()
    console.print(
        Panel(
        Align.center(Text("Password Generator", style=f"bold {LAVENDER}")), title=f"[bold {BLUE}] ligh[/][bold {LAVENDER}]key [/]",
            padding=(1,3),
            border_style=BORDER
        )
    )

    console.print(Align.center(f"[bold {TEXT}]Choose your preffered password length[/]"))
    default_length: bool | str = questionary.select(
            "",
            choices= [
                questionary.Choice("Default (18 length)",value=True),
                questionary.Choice("Custom",value=False),
                questionary.Choice("Back",value="back")
            ]
            ,qmark="◆",
        instruction="Navigate with ↑ ↓ and press Enter",
        pointer="➔",
            style=style
        ).ask()
    if default_length == "back" or default_length is None:
        return

    while True:
        try:
            length: int = -1 

            if not default_length:
                length: int = int(console.input("Enter your desired password length: "))
                if length < 4:
                    console.print("[bold #ff4040]Password length can't be less than 4![/]")
                    pause()
                    continue
                if length > 256:
                    console.print("[bold #ff4040]Password length can't be greater than 256![/]")
                    pause()
                    continue

                if length < 8:
                    is_sure: bool | None = below_length_warning(n=8)
                
                    if is_sure is None:
                        return
                    if not is_sure:
                        continue

            return length 

        except ValueError:
            console.print("Ener bw")

def password_generator_cli():
    """Entry point to the password generator"""

    desired_type_URI: bool | None = display_password_manager_home()
    
    if desired_type_URI is None:
        return
    
    password_length: int | None = ask_for_password_length()
   
    if password_length is None:
        return
    
    if password_length == -1:
        generated_password: str = generate_password(uri_safe=desired_type_URI)
    else:
        generated_password: str = generate_password(password_length,uri_safe=desired_type_URI)
    
    content = Group(
            Align.center(Text("Password Generated",style=f"bold {LAVENDER}")),
            Text(""),
            Align.center(Text("Generated password is going to be displayed in your terminal\n", style=f"bold {RED}"))
            )
    console.clear()
    console.print(
            Panel(
                content,
                padding=(1,3),
                border_style=BORDER
            )
        )
    console.print(f"[italic {MUTED}]press any key to continue or Ctrl + C for back[/]")
    input()
    console.print(f"[bold {LAVENDER}]Generated password[/][bold {BLUE}] ⤵ [/]")
    console.print(f"\n[bold {LAVENDER}]▶  ", end="")

    print(generated_password)
    
    console.print(f"\n[italic {MUTED}]Make sure to copy the generated password[/]")
    pause()
    return



