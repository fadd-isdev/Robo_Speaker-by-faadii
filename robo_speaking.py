import subprocess
print("Robo Speaker Created By Faddi")
print("Press 0 to exit")
while True:
    userinput = input("What Do You Want To Speak : ")
    if userinput != "0":
        command = f"""
        Add-Type -AssemblyName System.Speech
        $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
        $speak.Speak("{userinput}")
        """
        subprocess.run(["powershell", "-Command", command])
    else:
        command ="""
                Add-Type -AssemblyName System.Speech
                $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer
                $speak.Speak("You are gay")
                """
        subprocess.run(["powershell", "-Command", command])
        print("Come Again .")
        break