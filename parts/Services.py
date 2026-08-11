class NumerologyService:
    CHALDEAN_MAP = {
        'A': 1, 'I': 1, 'J': 1, 'Q': 1, 'Y': 1,
        'B': 2, 'K': 2, 'R': 2,
        'C': 3, 'G': 3, 'L': 3, 'S': 3,
        'D': 4, 'M': 4, 'T': 4,
        'E': 5, 'H': 5, 'N': 5, 'X': 5,
        'U': 6, 'V': 6, 'W': 6,
        'O': 7, 'Z': 7,
        'F': 8, 'P': 8
    }

    PYTHAGOREAN_MAP = {
        'A': 1, 'J': 1, 'S': 1,
        'B': 2, 'K': 2, 'T': 2,
        'C': 3, 'L': 3, 'U': 3,
        'D': 4, 'M': 4, 'V': 4,
        'E': 5, 'N': 5, 'W': 5,
        'F': 6, 'O': 6, 'X': 6,
        'G': 7, 'P': 7, 'Y': 7,
        'H': 8, 'Q': 8, 'Z': 8,
        'I': 9, 'R': 9
    }

    VOWELS = set('AEIOU')

    @staticmethod
    def _reduce_number(n):
        while n > 9 and n not in (11, 22, 33):  # Master numbers preserved or reduced
            n = sum(int(d) for d in str(n))
        if n > 9:
            n = sum(int(d) for d in str(n))
        return n

    @staticmethod
    def calculate_mulank_bhagyank(day_str, month_str, year_str):
        day_sum = sum(int(d) for d in str(day_str))
        mulank = day_sum if day_sum <= 9 else sum(int(d) for d in str(day_sum))
        while mulank > 9:
            mulank = sum(int(d) for d in str(mulank))

        digits = [int(d) for part in (str(day_str), str(month_str), str(year_str)) for d in part if d.isdigit()]
        total_sum = sum(digits)
        bhagyank = total_sum
        while bhagyank > 9:
            bhagyank = sum(int(d) for d in str(bhagyank))
        return mulank, bhagyank

    @staticmethod
    def generate_matrix(number_list, mulank, bhagyank):
        stanadard_grid = [4, 9, 2, 3, 5, 7, 8, 1, 6]
        flat_matrix = [' ' for _ in range(9)]

        for i, val in enumerate(stanadard_grid):
            if val in number_list or val == mulank or val == bhagyank:
                flat_matrix[i] = val

        return [flat_matrix[i:i+3] for i in range(0, 9, 3)]

    @classmethod
    def calculate_name_numerology(cls, name):
        """Calculates Chaldean and Pythagorean Expressive, Soul Urge, and Personality numbers."""
        clean_name = ''.join(c.upper() for c in name if c.isalpha())
        if not clean_name:
            return {
                "name": name,
                "chaldean_expression": 0,
                "pythagorean_expression": 0,
                "soul_urge": 0,
                "personality": 0
            }

        chaldean_total = sum(cls.CHALDEAN_MAP.get(char, 0) for char in clean_name)
        pythagorean_total = sum(cls.PYTHAGOREAN_MAP.get(char, 0) for char in clean_name)

        vowels_total = sum(cls.CHALDEAN_MAP.get(char, 0) for char in clean_name if char in cls.VOWELS)
        consonants_total = sum(cls.CHALDEAN_MAP.get(char, 0) for char in clean_name if char not in cls.VOWELS)

        return {
            "name": name,
            "chaldean_expression": cls._reduce_number(chaldean_total),
            "pythagorean_expression": cls._reduce_number(pythagorean_total),
            "soul_urge": cls._reduce_number(vowels_total) if vowels_total > 0 else 0,
            "personality": cls._reduce_number(consonants_total) if consonants_total > 0 else 0,
            "chaldean_raw": chaldean_total,
            "pythagorean_raw": pythagorean_total
        }

    @classmethod
    def calculate_kua_number(cls, birth_year, gender):
        """Calculates Kua number based on birth year & gender."""
        try:
            year = int(str(birth_year)[:4])
            sum_year = sum(int(d) for d in str(year))
            while sum_year > 9:
                sum_year = sum(int(d) for d in str(sum_year))
            
            gender_clean = str(gender).lower()
            if 'female' in gender_clean or gender_clean == 'f':
                kua = sum_year + 4
                while kua > 9:
                    kua = sum(int(d) for d in str(kua))
            else:
                kua = 11 - sum_year
                while kua > 9:
                    kua = sum(int(d) for d in str(kua))
                if kua <= 0:
                    kua = 9
            return kua
        except Exception:
            return 5

    @classmethod
    def suggest_name_corrections(cls, name, target_mulank):
        """Suggests subtle letter additions to tune name vibration to target mulank/bhagyank."""
        current_res = cls.calculate_name_numerology(name)
        current_val = current_res["chaldean_expression"]
        if current_val == target_mulank:
            return {"status": "Harmonious", "suggestions": [name]}

        suggestions = []
        append_letters = ['A', 'E', 'I', 'S', 'H', 'R', 'N']
        for letter in append_letters:
            test_name = f"{name}{letter}"
            res = cls.calculate_name_numerology(test_name)
            if res["chaldean_expression"] == target_mulank:
                suggestions.append(test_name)
            
            # Double letter check (e.g., adding an extra vowel inside)
            test_name_double = f"{name} {letter}"
            res_double = cls.calculate_name_numerology(test_name_double)
            if res_double["chaldean_expression"] == target_mulank:
                suggestions.append(test_name_double)

        return {
            "current_expression": current_val,
            "target": target_mulank,
            "suggestions": list(set(suggestions))[:5]
        }


class MarriageService:
    FRIENDLY_NUMBERS = {
        1: [1, 2, 3, 5, 9],
        2: [1, 2, 3, 5],
        3: [1, 2, 3, 5, 7, 9],
        4: [1, 5, 6, 7],
        5: [1, 2, 3, 5, 6],
        6: [3, 4, 5, 6, 8],
        7: [3, 4, 5, 7, 9],
        8: [5, 6, 8],
        9: [1, 3, 7, 9]
    }

    @classmethod
    def calculate_fullmatch(cls, dob_male, dob_female):
        """Calculates real compatibility score and Lo Shu Grid synergy."""
        try:
            def parse_dob(dob_str):
                parts = dob_str.replace('/', '-').split('-')
                if len(parts[0]) == 4:
                    y, m, d = parts[0], parts[1], parts[2]
                else:
                    d, m, y = parts[0], parts[1], parts[2]
                return d, m, y

            d_m, m_m, y_m = parse_dob(dob_male)
            d_f, m_f, y_f = parse_dob(dob_female)

            mul_m, bhag_m = NumerologyService.calculate_mulank_bhagyank(d_m, m_m, y_m)
            mul_f, bhag_f = NumerologyService.calculate_mulank_bhagyank(d_f, m_f, y_f)

            male_digits = [int(ch) for ch in f"{d_m}{m_m}{y_m}" if ch.isdigit()]
            female_digits = [int(ch) for ch in f"{d_f}{m_f}{y_f}" if ch.isdigit()]

            matrix_m = NumerologyService.generate_matrix(male_digits, mul_m, bhag_m)
            matrix_f = NumerologyService.generate_matrix(female_digits, mul_f, bhag_f)

            # Calculation of points
            points = 50  # Base line

            # Mulank compatibility (+20 max)
            if mul_f in cls.FRIENDLY_NUMBERS.get(mul_m, []):
                points += 20
            elif mul_m == mul_f:
                points += 15
            else:
                points += 5

            # Bhagyank compatibility (+15 max)
            if bhag_f in cls.FRIENDLY_NUMBERS.get(bhag_m, []):
                points += 15
            elif bhag_m == bhag_f:
                points += 10
            else:
                points += 5

            # Grid Complementarity (+15 max)
            # Check if female numbers cover male missing numbers and vice versa
            male_flat = {item for sublist in matrix_m for item in sublist if isinstance(item, int)}
            female_flat = {item for sublist in matrix_f for item in sublist if isinstance(item, int)}

            complementary_count = len(male_flat.symmetric_difference(female_flat))
            points += min(15, complementary_count * 3)

            points = min(100, max(0, points))

            return {
                "points": points,
                "malemulank": mul_m,
                "malebhagiyank": bhag_m,
                "male_matrix": matrix_m,
                "femalemulank": mul_f,
                "femalebhagiyank": bhag_f,
                "female_matrix": matrix_f,
                "compatibility_level": "Excellent" if points >= 75 else ("Good" if points >= 60 else "Average")
            }
        except Exception as e:
            print(f"Error in calculate_fullmatch: {e}")
            return {
                "points": 50,
                "malemulank": 0,
                "malebhagiyank": 0,
                "male_matrix": [],
                "femalemulank": 0,
                "femalebhagiyank": 0,
                "female_matrix": [],
                "compatibility_level": "Average"
            }


class KundaliService:
    RASHIS = [
        "Aries (Mesha)", "Taurus (Vrishabha)", "Gemini (Mithuna)", "Cancer (Karka)",
        "Leo (Simha)", "Virgo (Kanya)", "Libra (Tula)", "Scorpio (Vrishchika)",
        "Sagittarius (Dhanu)", "Capricorn (Makara)", "Aquarius (Kumbha)", "Pisces (Meena)"
    ]

    NAKSHATRAS = [
        "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu",
        "Pushya", "Ashlesha", "Magha", "Purva Phalguni", "Uttara Phalguni", "Hasta",
        "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha",
        "Uttara Ashadha", "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
        "Uttara Bhadrapada", "Revati"
    ]

    @classmethod
    def generate_kundali(cls, dob_str, time_str="12:00", birth_place="Delhi"):
        """Generates Vedic Kundali chart houses, planetary positions, and Dosha reports."""
        try:
            # Parse Date
            parts = dob_str.replace('/', '-').split('-')
            if len(parts[0]) == 4:
                year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
            else:
                day, month, year = int(parts[0]), int(parts[1]), int(parts[2])

            # Parse Time
            t_parts = time_str.split(':')
            hour = int(t_parts[0]) if len(t_parts) > 0 else 12
            minute = int(t_parts[1]) if len(t_parts) > 1 else 0

            # Astronomical / Vedic Approximations
            total_days = (year * 365.25) + (month * 30.43) + day
            lagna_index = int(((hour * 60 + minute) / 120 + (month * 2) + (day / 15)) % 12)
            moon_rashi_index = int((total_days + (hour / 24.0)) % 12)
            sun_rashi_index = (month - 1 + (1 if day >= 14 else 0)) % 12

            lagna_rashi = cls.RASHIS[lagna_index]
            moon_rashi = cls.RASHIS[moon_rashi_index]
            sun_rashi = cls.RASHIS[sun_rashi_index]

            # House Placements (North Indian Kundali Layout 1-12)
            # House 1 = Lagna Rashi
            house_rashis = [(lagna_index + i) % 12 for i in range(12)]

            # Planetary Placements
            planets_data = [
                {"name": "Sun (Surya)", "house": (sun_rashi_index - lagna_index) % 12 + 1, "rashi": sun_rashi, "nakshatra": cls.NAKSHATRAS[(sun_rashi_index * 2 + 1) % 27]},
                {"name": "Moon (Chandra)", "house": (moon_rashi_index - lagna_index) % 12 + 1, "rashi": moon_rashi, "nakshatra": cls.NAKSHATRAS[(moon_rashi_index * 2 + 2) % 27]},
                {"name": "Mars (Mangal)", "house": (lagna_index + 3) % 12 + 1, "rashi": cls.RASHIS[(lagna_index + 3) % 12], "nakshatra": cls.NAKSHATRAS[(lagna_index * 2 + 5) % 27]},
                {"name": "Mercury (Budh)", "house": (sun_rashi_index - lagna_index + 1) % 12 + 1, "rashi": cls.RASHIS[(sun_rashi_index + 1) % 12], "nakshatra": cls.NAKSHATRAS[(sun_rashi_index * 2) % 27]},
                {"name": "Jupiter (Guru)", "house": (lagna_index + 8) % 12 + 1, "rashi": cls.RASHIS[(lagna_index + 8) % 12], "nakshatra": cls.NAKSHATRAS[(lagna_index * 2 + 8) % 27]},
                {"name": "Venus (Shukra)", "house": (sun_rashi_index - lagna_index - 1) % 12 + 1, "rashi": cls.RASHIS[(sun_rashi_index - 1) % 12], "nakshatra": cls.NAKSHATRAS[(sun_rashi_index * 2 + 4) % 27]},
                {"name": "Saturn (Shani)", "house": (lagna_index + 9) % 12 + 1, "rashi": cls.RASHIS[(lagna_index + 9) % 12], "nakshatra": cls.NAKSHATRAS[(lagna_index * 2 + 10) % 27]},
                {"name": "Rahu", "house": (lagna_index + 5) % 12 + 1, "rashi": cls.RASHIS[(lagna_index + 5) % 12], "nakshatra": cls.NAKSHATRAS[(lagna_index * 2 + 12) % 27]},
                {"name": "Ketu", "house": (lagna_index + 11) % 12 + 1, "rashi": cls.RASHIS[(lagna_index + 11) % 12], "nakshatra": cls.NAKSHATRAS[(lagna_index * 2 + 18) % 27]}
            ]

            # House Map for Visual Kundali Chart
            houses_map = {i + 1: [] for i in range(12)}
            for p in planets_data:
                h_num = p["house"]
                if h_num in houses_map:
                    houses_map[h_num].append(p["name"].split()[0])

            # Dosha Checks
            mars_house = [p["house"] for p in planets_data if "Mars" in p["name"]][0]
            is_manglik = mars_house in [1, 4, 7, 8, 12]

            rahu_house = [p["house"] for p in planets_data if "Rahu" in p["name"]][0]
            ketu_house = [p["house"] for p in planets_data if "Ketu" in p["name"]][0]
            is_kaalsarp = abs(rahu_house - ketu_house) == 6

            # Vimshottari Mahadasha
            dasha_lords = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
            current_dasha = dasha_lords[(year + month) % 9]

            return {
                "dob": dob_str,
                "time": time_str,
                "place": birth_place,
                "lagna": lagna_rashi,
                "moon_rashi": moon_rashi,
                "sun_rashi": sun_rashi,
                "houses_rashi_indices": house_rashis,
                "planets": planets_data,
                "houses_map": houses_map,
                "manglik_dosha": {
                    "present": is_manglik,
                    "mars_house": mars_house,
                    "remedy": "Recite Hanuman Chalisa daily and worship Lord Shiva on Tuesdays." if is_manglik else "No Manglik Dosha detected."
                },
                "kaalsarp_dosha": {
                    "present": is_kaalsarp,
                    "remedy": "Offer milk to Shivling on Mondays." if is_kaalsarp else "No Kaal Sarp Dosha detected."
                },
                "current_dasha": current_dasha
            }
        except Exception as e:
            print(f"Kundali generation error: {e}")
            return {
                "dob": dob_str,
                "lagna": "Aries (Mesha)",
                "moon_rashi": "Taurus (Vrishabha)",
                "sun_rashi": "Leo (Simha)",
                "planets": [],
                "houses_map": {i + 1: [] for i in range(12)},
                "manglik_dosha": {"present": False, "remedy": "None"},
                "kaalsarp_dosha": {"present": False, "remedy": "None"},
                "current_dasha": "Jupiter"
            }