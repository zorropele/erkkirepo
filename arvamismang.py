#!/usr/bin/env python3
"""
Lihtne arvamismäng - arvuta õige number ära!
"""

import random

def main():
    print("=" * 50)
    print("  🎮 TERE TULEMAST ARVAMISMÄNGU! 🎮")
    print("=" * 50)
    print()

    # Vali juhuslik number 1 ja 100 vahel
    oige_number = random.randint(1, 100)
    katsed = 0
    max_katsed = 10

    print(f"Arva ära number 1 ja 100 vahel!")
    print(f"Sul on {max_katsed} katset.\n")

    while katsed < max_katsed:
        try:
            # Küsi kasutajalt sisend
            vastus = input(f"Katse {katsed + 1}/{max_katsed}: ")

            # Luba kasutajal loobuda
            if vastus.lower() in ['quit', 'exit', 'lopeta']:
                print(f"\nÕige number oli {oige_number}. Nägemist!")
                return

            number = int(vastus)
            katsed += 1

            # Kontrolli kas arvas õigesti
            if number == oige_number:
                print("\n" + "🎉" * 20)
                print(f"  PALJU ÕNNE! Arvasid õigesti!")
                print(f"  Kasutasid {katsed} katset.")
                print("🎉" * 20)
                break
            elif number < oige_number:
                print("📈 Liiga väike! Proovi suuremat numbrit.")
            else:
                print("📉 Liiga suur! Proovi väiksemat numbrit.")

            # Kui katsed otsas
            if katsed == max_katsed:
                print("\n" + "😢" * 20)
                print(f"  Kahjuks said katsed otsa!")
                print(f"  Õige number oli: {oige_number}")
                print("😢" * 20)

        except ValueError:
            print("⚠️  Palun sisesta korrektne number!")
        except KeyboardInterrupt:
            print(f"\n\nÕige number oli {oige_number}. Nägemist!")
            return

    # Küsi kas tahab uuesti mängida
    print()
    uuesti = input("Kas tahad uuesti mängida? (jah/ei): ")
    if uuesti.lower() in ['jah', 'j', 'y', 'yes']:
        print("\n" * 2)
        main()
    else:
        print("\nTänan mängimast! Nägemist! 👋")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nNägemist! 👋")
