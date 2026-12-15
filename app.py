from engine.engine import *
from password_generator.password_generator_cli import password_generator_cli as display_password_generator

from rich.console import Console, Group
from rich.panel import Panel
from rich.align import Align
from rich.table import Table
from rich.text import Text
from rich import box
import questionary, string, os

# colors 
LAVENDER = "#b4befe"
BLUE = "#89b4fa"
TEAL = "#94e2d5"
GREEN = "#a6e3a1"
TEXT = "#cdd6f4"
MUTED = "#a6adc8"
BORDER = "#45475a"
RED = "#e78284"

style = questionary.Style([
    ("qmark", f"fg:{LAVENDER} bold"),
    ("question", f"fg:{TEXT} bold"),
    ("answer", f"fg:{GREEN}"),
    ("pointer", f"fg:{BLUE} bold"),
    ("highlighted", f"fg:{BLUE} bold"),
    ("selected", f"fg:{GREEN}"),
    ("separator", f"fg:{BORDER}"),
    ("instruction", f"fg:{MUTED}"),
])


def _config_set_new_master_password() -> str:
    """Set and confirm a new master password."""
    console.print(
        Panel(
            "[bold #b4befe]lighKey[/] [#a6adc8]// Master Password Setup[/]",
            border_style="#45475a",
            padding=(1, 2),
        )
    )

    while True:
        master_passwd = questionary.password(
            "Set a master password:",
            qmark="🔐",
            style=style,
        ).ask()

        if master_passwd is None:
            raise KeyboardInterrupt

        if not master_passwd:
            console.print("[bold red]✗ Password cannot be empty![/]")
            continue

        errors: list = []

        if len(master_passwd) < 8:
            errors.append("At least 8 characters")
        if not any(c in string.ascii_uppercase for c in master_passwd):
            errors.append("At least one uppercase letter")
        if not any(c in string.ascii_lowercase for c in master_passwd):
            errors.append("At least one lowercase letter")
        if not any(c in string.digits for c in master_passwd):
            errors.append("At least one digit")
        if not any(c in string.punctuation for c in master_passwd):
            errors.append("At least one special character")

        if errors:
            console.print(
                Panel(
                    "\n".join(f"[#f38ba8]✗[/] {error}" for error in errors),
                    title="[bold #f38ba8]Password requirements[/]",
                    border_style="#f38ba8",
                    padding=(1, 2),
                )
            )
            continue

        console.print("[bold #a6e3a1]✓ Password meets all requirements.[/]")

        re_check = questionary.password(
            "Confirm your master password:",
            qmark="🔐",
            style=style,
        ).ask()

        if re_check is None:
            raise KeyboardInterrupt

        if re_check != master_passwd:
            console.print("[bold red]✗ Passwords don't match. Try again.[/]")
            continue

        console.print("[bold #a6e3a1]✓ Master password confirmed.[/]")
        return master_passwd


class AppExit(Exception):
    """Signal that the app should exit"""



def clear():
    os.system("clear")

class Ux:
    """Handle the terminal UI and user interactions"""

    def welcome(self):
        """Show the welcome screen"""

        clear()
        title = Text(justify="center")
        title.append("ligh", style="bold #b4befe")
        title.append("Key", style="bold #89dceb")

        content = Text(justify="center")
        content.append("Your Computer, Your Vault.\n", style="bold #cdd6f4")
        content.append("Protected by you.", style="#a6adc8")

        tagline = Text(
            "\nPRIVATE  •  ENCRYPTED  •  YOURS",
            style="bold #89b4fa",
            justify="center",
        )

        panel_content = Text(justify="center")
        panel_content.append(title)
        panel_content.append("\n\n")
        panel_content.append(content)
        panel_content.append("\n")
        panel_content.append(tagline)

        console.print()
        console.print(
            Align.center(
                Panel(
                    Align.center(panel_content),
                    title="[bold #b4befe] ◆ SECURE VAULT ◆ [/]",
                    subtitle="[#a6adc8]PASSWORD MANAGER[/]",
                    border_style="#45475a",
                    box=box.DOUBLE,
                    padding=(2, 5),
                    width=60,
                )
            )
        )
    def bye(self):
        """Show the exit screen"""

        clear()

        title = Text()
        title.append("ligh", style=f"bold {LAVENDER}")
        title.append("Key", style="bold #89dceb")

        content = Group(
            Align.center(title),
            Text(""),
            Align.center(
                Text("Your vault. Your privacy.", style=f"bold {TEXT}")
            ),
            Align.center(
                Text("Thanks for using lighKey.", style=MUTED)
            ),
            Text(""),
            Align.center(
                Text(
                    "PRIVATE  •  ENCRYPTED  •  YOURS",
                    style=f"bold {BLUE}",
                )
            ),
        )

        console.print()
        console.print(
            Align.center(
                Panel(
                    content,
                    title=f"[bold {LAVENDER}]◆ SESSION CLOSED ◆[/]",
                    border_style=BORDER,
                    box=box.DOUBLE,
                    padding=(2, 5),
                    width=60,
                )
            )
        )

    
    def password_display_warning(self) -> None | bool:
        """show warning for password displaying"""
        
        content = Group(
            Align.center(
                Text("Your password will be displayed", style = "#e78384" )
            )
        )    
        console.print(
            Align.center(
                Panel(
                    content,
                    box=box.ROUNDED,
                    title=f"[bold {RED}]Warning ![/]",
                    padding=(2,2),
                    width=console.width,
                    border_style='red',

                )

            )
        )

        sure = questionary.select(
            "Select",
            qmark="",
            instruction="",
            pointer="❯",
            choices=[
                questionary.Choice("Yes, display my passwords", value=True),
                questionary.Choice("No, don't display my passwords", value=False)
            ],
            style=style
        ).ask()
        return sure



    def main_menu(self, account_count=0) -> str:
        """Show the main menu and return the selected action"""

        clear()

        stats = Table.grid(expand=True, padding=(1, 3))
        stats.add_column(justify="center")
        stats.add_column(justify="center")
        stats.add_row(
            "[dim]VAULT STATUS[/dim]",
            "[dim]SAVED ACCOUNTS[/dim]",
        )
        
        stats.add_row(
            "[bold bright_green]● UNLOCKED[/bold bright_green]",
            f"[bold bright_cyan]{account_count}[/bold bright_cyan]",
        )
        console.print(
            Panel(
                stats,
                title="[bold white]◈ lighKey ◈[/bold white]",
                border_style="bright_blue",
                box=box.ROUNDED,
            )
        )

        console.print(
            Align.center(
                Text("What would you like to do?", style="bold white")
            )
        )
        console.print()

        choice = questionary.select(
            "Select",
            qmark="",
            pointer="❯",
            instruction="Navigate with ↑ ↓ and press Enter",
            choices=[
                questionary.Separator("─── PASSWORDS ───"),
                questionary.Choice("  🪪  Generate Password", value="generate"),
                questionary.Choice("  ➕  Add new account", value="add"),
                questionary.Choice("  ✏️  Edit account", value="update"),
                questionary.Choice("  🔎  Search accounts", value="search"),
                questionary.Choice("  📋  View all accounts", value="view_all"),
                questionary.Choice("  🗑️  Delete account", value="delete"),
                questionary.Separator("──── SECURITY ────"),
                questionary.Choice("  🔒  Lock vault", value="lock"),       
                questionary.Choice("  🚪  Exit lighKey", value="exit"),
            ],
            style=questionary.Style([
                ("question", "bold fg:#bd93f9"),
                ("pointer", "bold fg:#8be9fd"),
                ("highlighted", "bold fg:#8be9fd"),
                ("selected", "fg:#50fa7b"),
                ("separator", "fg:#6272a4"),
            ]),
        ).ask()
        if choice == "exit":
            raise AppExit
        return choice


    @staticmethod
    def get_input(prompt, instruction="",validation_msg=''):
        """Get non-empty text from the user"""

        try:
            return questionary.text(
                prompt,
                qmark="❯",
                instruction=instruction,
                validate=lambda text: (
                    bool(text.strip()) or f"{validation_msg}"
                ),
            ).ask()

        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
            return None

        except EOFError:
            raise AppExit
        
    
    @staticmethod
    def success_msg(message: str):
        """Display a success message  """

        console.print(
            Panel(
                Align.center(
                    Text(f"✓  {message}", style="bold bright_green")
                ),
                border_style="green",
                box=box.ROUNDED,
                padding=(1, 3),
            )
        )


    @staticmethod
    def pause() -> None:
        """ Wait for the user to press enter"""

        console.print(f"\n[{BORDER}]{'─' * 24}[/]")
        console.print(
            f"[bold {LAVENDER}] ↵[/] [italic {MUTED}]Press Enter to continue [/]",
            end="",
        )
        console.input()

    
    @staticmethod
    def error_msg(title: str, message: str) -> None:
        """Display an error message """
        console.print()
        console.print(
            Align.center(
                Panel(
                    Group(
                        Align.center(
                            Text(f"✗  {title}", style=f"bold {RED}")
                        ),
                        Text(""),
                        Align.center(Text(message, style=TEXT)),
                    ),
                    border_style=RED,
                    box=box.ROUNDED,
                    padding=(1, 3),
                    width=60,
                )
            )
        )
        console.print()



    def handle_error(self, error: Exception) -> None:
        """get a friendly error message for application error"""
        
        errors: dict = {
            ConfigError: (
                "Configuration Failed",
                "Unable to initialize the vault.",
            ),
            FileError: (
                "Vault Access Failed",
                "Unable to read or save the vault.",
            ),
            VaultFormatError: (
                "Invalid Vault Data",
                "The vault data may be corrupted or invalid.",
            ),
            EncodeError: (
                "Encoding Failed",
                "Unable to prepare data for secure storage.",
            ),
            DecodeError: (
                "Decoding Failed",
                "Unable to read the stored data.",
            ),
        }

        title, message = errors.get(
            type(error),
            (
                "Operation Failed",
                "The operation could not be completed.",
            ),
        )

        self.error_msg(title, message)


    def ui_for_add_entry(self, master_key,search_key: bytes, aes:object):
        """Handle adding a new entry"""

        while True:
            site_name = Ux.get_input("Enter site name:",
            '',
            "Sitename cannot be empty"
            ) 
            if site_name is None:
                return

            exists: bool = Entries.is_site_exists(search_key,master_key,site_name) 
            if exists:
                console.print("[yellow]⚠ This site already exists![/yellow]")
                again: str = questionary.select(
                    "What would you like to do?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Try another site", value="retry"),
                        questionary.Choice("Back to main menu", value="back"),
                    ],
                ).ask()

                if again == "retry":
                    continue
                elif again is None or again == "back":
                    return
            break

        while True:
            user_name =questionary.text(
                "Enter username to save with:",
                qmark='❯'
            ).ask()

            if user_name is None:
                return
           
            if not user_name.strip():
                user_name = questionary.select(
                    "Do you want to leave it empty?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Yes",value="N/A"),
                        questionary.Choice("No", value="no")
                    ]
                ).ask()
            if user_name =="no":
                continue
            if user_name is None:
                return
            break
            
        while True:
            site_passwd = questionary.password(
                "Enter site password:",
                qmark="❯",
                validate=lambda t: bool(t.strip()) or "Password cannot be empty!"
            ).ask()

            if site_passwd is None:
                return      
            break
        
        Entries.add_new_entriy(master_key,search_key,aes,site_name,site_passwd,user_name)
        Ux.success_msg("Successfully added added your account!")
        Ux.pause()



    def ui_for_remove_entry(self, master_key: bytes,search_key: bytes, aes:object):
        """Handle removing a entry"""
        
        while True:
            site_name = Ux.get_input(
                    "Enter site name to remove:",
                    "",
                    "Sitename cannot be empty"
                ) 

            if site_name is None:
                return
            
            site_exists: bool = Entries.is_site_exists(search_key,master_key,site_name)

            if not site_exists:
                console.print("[yellow]⚠ Site does not exist![/yellow]")
                again = questionary.select(
                    "What would you like to do?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Try another site", value="retry"),
                        questionary.Choice("Back to main menu", value="back"),
                    ],
                ).ask()

                if again == "retry":
                    continue
                elif again == "back" or again is None:
                    return

            else:
                confirm = questionary.select(
                    f"Remove {site_name}?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Yes, remove", value="yes"),
                        questionary.Choice("No, cancel", value="no"),
                    ],
                ).ask()

                if confirm != "yes":
                    return

                Entries.remove_entry(master_key,search_key,site_name)
                Ux.success_msg(f"Successfully removed your {site_name}")
                Ux.pause()
                return



    def ui_for_search_entry(self, master_key: bytes,search_key: bytes, aes:object):
        """Handle searching for and displaying an entry"""
        
        def show_entry(site, username, passwd):
            """Ask whether to display the password on screen and show it accordingly"""
            while True:
                reveal = questionary.select(
                    "What would you like to do?",
                    choices=[
                        "Reveal password",
                        "Keep password hidden",
                        "Back",
                    ],
                    qmark="🔐",
                    pointer="❯",
                    style=style,
                ).ask()
                if reveal is None or reveal == 'Back':
                    return False

                if reveal == "Reveal password":
                    ask = self.password_display_warning()

                    if ask is None or not ask:
                        continue
                    
                elif reveal == "Keep password hidden":
                    passwd = '*'*10
                break

            content = Text()

            content.append("SITE\n", style=f"bold {BLUE}")
            content.append(f"{site}\n\n", style=TEXT)

            content.append("USERNAME\n", style=f"bold {TEAL}")
            content.append(f"{username}\n\n", style=TEXT)

            content.append("PASSWORD\n", style=f"bold {GREEN}")
            content.append(passwd, style=f"bold {GREEN}")
            console.print()

            clear()

            console.print(
                Panel(
                    content,
                    title=f"[bold {LAVENDER}]🔐 lighKey[/]",
                    subtitle=f"[dim {MUTED}]Credential details[/]",
                    border_style=LAVENDER,
                    box=box.ROUNDED,
                    padding=(1, 3),
                )
            )
            console.print()
            return True

        while True:
            site_name =Ux.get_input(
                "Enter site name to search:",
                "",
                "Sitename cannot be empty"
                ) 

            if site_name is None:
                return

            site_exists: bool = Entries.is_site_exists(search_key,master_key,site_name)

            if not site_exists:
                console.print("[yellow]⚠ Site does not exist![/yellow]")
                again = questionary.select(
                    "What would you like to do?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Try another site", value="retry"),
                        questionary.Choice("Back to main menu", value="back"),
                    ],
                ).ask()

                if again == "retry":
                    continue
                elif again == "back" or again is None:
                    return
    
            else: 
                data: tuple = Entries.search_entry(master_key,search_key,aes,site_name)
                if data:
                    
                    show = show_entry(data[0],data[1],data[1+1])

                    if show is None:
                        return
                    if show :
                        Ux.success_msg(f"{site_name} found successfully!")
                        Ux.pause()
                        return
                else:
                    console.print("[yellow]Entry not found.[/yellow]")
                    return         
   


    def ui_for_search_all_entries(self, master_key: bytes, search_key: bytes, aes: object):
        """Display all saved password entries"""

        def show_all_entries(all_entries):
            while True:
                reveal = questionary.select(
                    "What would you like to do?",
                    choices=[
                    "Reveal passwords",
                    "Keep passwords hidden",
                    "Back",
                    ],
                    qmark="🔐 ",
                    pointer="❯",
                    style=style,
                ).ask()

                if reveal is None or reveal == "Back":
                    return
                reveal: bool = reveal == "Reveal passwords" 
                
                if reveal:
                    ask = self.password_display_warning()

                    if ask is None or not ask:
                        continue
                break
            
            clear()

            console.print()
            console.print(
                Panel(
                    "[bold #b4befe]lighKey[/] [#a6adc8]// Saved Credentials[/]",
                    border_style=LAVENDER,
                    box=box.ROUNDED,
                    padding=(1, 2),
                )
            )

            for i, (site, user, passwd) in enumerate(all_entries, start=1):
                 
                content = Text()
                content.append("SITE\n", style=f"bold {BLUE}")
                content.append(f"{site}\n\n", style=TEXT)
                content.append("USERNAME\n", style=f"bold {TEAL}")
                content.append(f"{user}\n\n", style=TEXT)
                content.append("PASSWORD\n", style=f"bold {GREEN}")
                content.append(
                    passwd if reveal else "•" * 10,
                    style=TEXT if reveal else MUTED,
                )
                content.append("\n\n")
                content.append(
                    f"Entry {i}",
                    style=f"dim {MUTED}",
                )
                console.print(
                    Panel(
                        content,
                        border_style=BORDER,
                        box=box.ROUNDED,
                        padding=(1, 2),
                    )
                )

            console.print(
                f"\n[dim {MUTED}]{len(all_entries)} credentials stored[/]"
            )
            return True


        all_entries = Entries.search_all_entries(aes)
        if show_all_entries(all_entries)  is None:
            return
        
        Ux.pause()
        return                                       



    def ui_for_update_entry(self, master_key: bytes,search_key: bytes, aes:object):
        """Handle updating an existing password entry"""        
        
        def _get_new_username():
            username = questionary.text(
                "Enter new username:",
                '',qmark='❯'
            ).ask()
            return username

        def _get_new_passwd():
            while True:
                passwd = questionary.password(
                    "Enter new password:",
                    qmark="❯",
                ).ask()
                if passwd is None:
                    return
                if not passwd.strip():
                    console.print(
                        '[bold red] password cannot be empty'
                    )
                    continue
                return passwd

        def _get_new_site_name():
            sitename = Ux.get_input(
                "Enter new site name:",
                '',
                'Site name cannot be empty!'
            )                                                       

            return sitename
        
        while True:
            old_site_name = questionary.text(
                "Enter the site name to update:",
                validate=lambda t: bool(t.strip()) or "Sitename cannot be empty"
            ).ask()

            if old_site_name is None:
                return

            site_exists: bool = Entries.is_site_exists(search_key,master_key,old_site_name)
            if not site_exists:
                console.print("[yellow]⚠ Site does not exist![/yellow]")
                again = questionary.select(
                    "What would you like to do?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Try another site", value="retry"),
                        questionary.Choice("Back to main menu", value="back"),
                    ],
                ).ask()

                if again == "retry":
                    continue
                elif again == "back" or again is None:
                    return
            
            while True:
                operation = questionary.select(
                    "What do you want to update?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Update username", value="username"),
                        questionary.Choice("Update password", value="password"),
                        questionary.Choice("Update site name", value="site"),
                        questionary.Choice("Back to previous screen", value="back"),
                    ],
                ).ask()

                if operation is None:
                    break
                if operation == "back":
                    break                 

                old_site_name, old_user_name, old_passwd = Entries.search_entry(
                         master_key, search_key, aes, old_site_name
                )

                site_name = old_site_name
                site_user_name = old_user_name
                site_passwd = old_passwd
                back = False
                if operation == "username":
                    while True:
                        new_username = _get_new_username()
                        if new_username is None:
                            back = True
                            break
                        if not new_username.strip():
                            choice = questionary.select(
                                "Do you want to leave it empty?",
                                qmark="❯",
                                choices=[
                                    questionary.Choice("Yes", value="N/A"),
                                    questionary.Choice("No", value="retry"),
                                    questionary.Choice("Back", value="back"),
                                ],
                            ).ask()

                            if choice == "retry":
                                continue

                            if choice == "back" or choice is None:
                                back = True
                                break

                            new_username = choice
                        break
                    site_user_name = new_username

                elif operation == "password":
                    new_passwd = _get_new_passwd()

                    if new_passwd is None:
                        continue
                    site_passwd = new_passwd

                elif operation == "site":
                    while True:
                        new_site_name = _get_new_site_name()

                        if new_site_name is None:
                            back = True
                            break
                        site_name = new_site_name

                        if (Entries.is_site_exists(search_key, master_key, new_site_name)):
                            console.print("[yellow]⚠ This site already exists![/yellow]")
                            again: str = questionary.select(
                            "What would you like to do?",
                             qmark="❯",
                             choices=[
                                     questionary.Choice("Try another site", value="retry"),
                                     questionary.Choice("Back to main menu", value="back"),
                          ],
                         ).ask()
                            if again is None or again == 'back':
                                back=True
                                break 
                            elif again =='retry':
                                continue

                        break  
                if back:
                    continue

                confirm = questionary.select(
                    f"Update entry for {site_name}?",
                    qmark="❯",
                    choices=[
                        questionary.Choice("Yes, update", value="yes"),
                        questionary.Choice("No, cancel", value="no"),
                    ],
                ).ask()

                if confirm != "yes":
                    continue
                if old_site_name != site_name:
                    Entries.remove_entry(
                        master_key,
                        search_key,
                        old_site_name
                        )

                Entries.add_new_entriy(
                    master_key,
                    search_key,
                    aes,
                    site_name,
                    site_passwd,
                    site_user_name,
                )

                Ux.success_msg("Entry updated successfully!")
                Ux.pause()
                return      

    def ui_for_vault_lock(self,*args: any) -> None:
        """Show the locked screen and return to login"""

        clear()
        
        title = Text()
        title.append("ligh", style=f"bold {LAVENDER}")
        title.append("Key", style="bold #89dceb")

        content = Group(
            Align.center(title),
            Text(""),
            Align.center(
                Text("VAULT  LOCKED\n\n", style=BLUE)
            ),
            Align.center(
                Text("Your vault ◆ Your privacy", style=f"bold {TEXT}")
            ),
        )
        console.print(     
                Panel(
                    Align.center(content),
                    box=box.DOUBLE,
                    border_style='#585b70',
                    padding=(1,3),
                    expand=True
                )   
        )
        login_and_get_master_key()
    
        

def ui_for_config():
    """Set up the vault and master password if it doesn't exist."""

    if os.path.exists(VAULT):
        return

    new_master_passwd: str = _config_set_new_master_password()
    if new_master_passwd is None:
        raise AppExit
        
    config(new_master_passwd)
    console.print(
            Panel(
                Align.center("[bold #a6e3a1]✓ Vault configured successfully[/]"),
                border_style=GREEN,
                box=box.ROUNDED,
                padding=(1, 2),
         )
    )
    console.print(f"[bold {GREEN}]Restarting...[/]")
    Ux.pause()
    return main()

def login_and_get_master_key() -> bytes:
    """Prompt for the master password and unlock the vault"""
    
    while True:
        ui.welcome()
        master_passwd = questionary.password(
            "Enter master password:",
            qmark="🗝️",
            style=style,
            validate=lambda value: (
                bool(value) or "Master password cannot be empty."
            ),
        ).ask()

        if master_passwd is None:
            raise AppExit

        console.print(
            '[bold blue]Verifying your master password...'
        )
        
        master_key = Master.verify_master_password_and_get_master_key(master_passwd)
        
        if not master_key:
            console.print(
                f"[bold {RED}]✗ Incorrect master password. Try again.[/]"
            )
            Ux.pause()
            continue
        return master_key
    


def main():
    """Run the main application loop"""   

    ui.welcome()
    Ux.pause()
    clear()
    ui_for_config()
    master_key: bytes = login_and_get_master_key()
   
    data: dict = File.load_metadata()
    sub_key_salt: bytes = File.load_sub_key_salt(data)
    search_key_salt: bytes = File.load_search_key_salt(data)
  
    sub_key: bytes = Master.get_key(sub_key_salt,master_key)
    search_key: bytes = Master.get_key(search_key_salt,master_key)
    aes: AESGCM = AESGCM(sub_key)

    while True:
        account_count: int = len(File.load_entries())
        operation_value: str = ui.main_menu(account_count)
        
        functions: dict = {
            "generate":display_password_generator,
            "add": ui.ui_for_add_entry,
            "update": ui.ui_for_update_entry,
            "search": ui.ui_for_search_entry,
            "view_all": ui.ui_for_search_all_entries,
            "delete": ui.ui_for_remove_entry,
            "lock":ui.ui_for_vault_lock,
        }
        operation = functions.get(operation_value)

        if operation is None:
            raise AppExit

        if operation_value == "generate":
            try:
                operation()
            except (KeyboardInterrupt):
                ...
            except (ValueError, TypeError):
                Ux.error_msg("Oops! An internal error occured",
                             "lighkey is sorry for this error")
                Ux.pause()
            continue


        else:
            try:
                operation(master_key, search_key, aes)

            except (
                ConfigError,
                FileError,
                VaultFormatError,
                EncodeError,
                DecodeError,
            ) as e:
                ui.handle_error(e)
                Ux.pause()
                    
        
if __name__ == "__main__":
    ui = Ux()
    try:
        console = Console()
        main()

    except(KeyboardInterrupt, AppExit, EOFError):
        ui.bye()
        raise SystemExit(0)

    except (
            ValueError,
            ConfigError,
            FileError,
            VaultFormatError,
            EncodeError,   
            DecodeError,
            ) as e:
                ui.handle_error(e)
                raise SystemExit(1)
