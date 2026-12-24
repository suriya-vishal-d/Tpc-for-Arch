from pathlib import Path
import subprocess

def read(path):
    try:
        return Path(path).read_text().strip()
    except Exception:
        return None

def cpuread():
    CPUFREQ = Path("/sys/devices/system/cpu/cpu0/cpufreq")
    print("Governor:", read(CPUFREQ / "scaling_governor"))
    print("\nEPP:", read(CPUFREQ / "energy_performance_preference"))
    print("\nCurrent freq",int(read(CPUFREQ/"scaling_cur_freq"))/1000,"Mhz")
    print("\nAvailable governors:", read(CPUFREQ / "scaling_available_governors"))
    print("\nAvailable EPP:",read(CPUFREQ/"energy_performance_available_preferences"))

def tempsread():
    TEMPS=Path("/sys/class/hwmon")
    for h in TEMPS.glob("hwmon*"):
        if(read(h/"name")=="coretemp"):
            print("Cpu temps")
            for t in h.glob("temp*_input"):
                print("   Temps",int(read(t))/1000,"C")
        
        
    

if __name__ == "__main__":
    tempsread()
    cpuread()