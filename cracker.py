import hashlib
import time
import sys

def start_cracking():
    # 1. Input Section
    print("--- GAURAV'S ADVANCED CRACKER ---")
    target = input("[+] target hash enter : ").strip()
    
    # Kali Linux ki default wordlist ka rasta
    wordlist = "/usr/share/wordlists/rockyou.txt"
    
    # 2. Timer Shuru
    start_time = time.time()
    counter = 0

    try:
        # 3. File ko open karna
        with open(wordlist, 'r', encoding='latin-1') as f:
            for line in f:
                password = line.strip()
                counter += 1
                
                # 4. Hashing Logic (SHA-256)
                guess = hashlib.sha256(password.encode()).hexdigest()
                
                # Update dena
                if counter % 100000 == 0:
                    print(f"[*] Abhi tak {counter} passwords check ho chuke hain...")

                # 5. Matching Logic
                if guess == target:
                    end_time = time.time()
                    print("\n" + "="*40)
                    print(f"[!] SUCCESS! Password mil gaya: {password}")
                    print(f"[!] Time: {round(end_time - start_time, 2)} seconds")
                    print(f"[!] Total Attempts: {counter}")
                    print("="*40)
                    return # Yeh ab sahi kaam karega kyunki yeh function ke andar hai

        # Agar pura loop khatam ho jaye aur password na mile
        print("\n[-] Sorry bhai, ye password meri list mein nahi hai.")

    except FileNotFoundError:
        print("[X] Error: RockYou.txt nahi mili! 'sudo gunzip /usr/share/wordlists/rockyou.txt.gz' chalao.")
    except KeyboardInterrupt:
        print("\n[!] Tune program beech mein hi rok diya!")
    except Exception as e:
        print(f"[X] Kuch galat hua: {e}")

if __name__ == "__main__":
    start_cracking()
