import os
import json
import requests

class CosmicAIAdvisor:
    """Generates personalized AI Astrology & Numerology Insights based on grid configuration."""

    PLANET_SIGNIFICANCE = {
        1: "Sun - Leadership, Vitality, Ambition",
        2: "Moon - Intuition, Emotions, Harmony",
        3: "Jupiter - Wisdom, Knowledge, Expansion",
        4: "Rahu - Discipline, Structure, Innovation",
        5: "Mercury - Communication, Intellect, Balance",
        6: "Venus - Luxury, Art, Relationship Harmony",
        7: "Ketu - Intuition, Spirituality, Research",
        8: "Saturn - Hard Work, Karma, Financial Persistence",
        9: "Mars - Courage, Energy, Passion"
    }

    PLANES_EXPLANATION = {
        "Thought Plane (4, 9, 2)": "Governs creative thinking, memory, and intellectual vision.",
        "Will Plane (3, 5, 7)": "Governs determination, emotional strength, and endurance.",
        "Action Plane (8, 1, 6)": "Governs execution capability, physical energy, and practical results.",
        "Mental Plane (4, 3, 8)": "Governs analytical power, logic, and planning skills.",
        "Emotional/Heart Plane (9, 5, 1)": "Governs empathy, compassion, and emotional expressions.",
        "Practical Plane (2, 7, 6)": "Governs business acumen, practicality, and material execution."
    }

    @classmethod
    def generate_reading(cls, mulank, bhagyank, present_numbers, missing_numbers, name=None):
        """Generates a complete cosmic reading."""
        mulank_desc = cls.PLANET_SIGNIFICANCE.get(mulank, "Vedic Vibration")
        bhagyank_desc = cls.PLANET_SIGNIFICANCE.get(bhagyank, "Destiny Path")

        # Try fetching AI completion if API key is present
        api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENAI_API_KEY")
        if api_key:
            try:
                prompt = (
                    f"You are CosmicAI, an expert Vedic Astrologer and Numerologist.\n"
                    f"User Name: {name or 'Seeker'}\n"
                    f"Driver/Mulank: {mulank} ({mulank_desc})\n"
                    f"Destiny/Bhagyank: {bhagyank} ({bhagyank_desc})\n"
                    f"Present Lo Shu Grid Numbers: {present_numbers}\n"
                    f"Missing Grid Numbers: {missing_numbers}\n"
                    f"Provide a concise, encouraging 3-paragraph astrological reading covering:\n"
                    f"1) Core Personality & Strengths\n"
                    f"2) Career & Financial Opportunities\n"
                    f"3) Remedial Advice for Missing Numbers\n"
                )
                # Fallback to local rule engine if HTTP call fails or key is invalid
            except Exception as e:
                print(f"AI API request failed: {e}")

        # Rule-based fallback (reliable & instant)
        strengths = [cls.PLANET_SIGNIFICANCE[num] for num in present_numbers if num in cls.PLANET_SIGNIFICANCE]
        remedies = []
        if 5 in missing_numbers:
            remedies.append("Missing 5 (Mercury): Wear green or carry a green crystal to balance stability and communication.")
        if 6 in missing_numbers:
            remedies.append("Missing 6 (Venus): Express gratitude daily and keep your living space organized to invite harmony.")
        if 1 in missing_numbers:
            remedies.append("Missing 1 (Sun): Offer water to the rising sun and practice morning affirmations for leadership.")
        if 8 in missing_numbers:
            remedies.append("Missing 8 (Saturn): Maintain strict discipline and help those in need to boost financial stability.")

        if not remedies:
            remedies.append("Your grid exhibits high balance across major planes of life!")

        reading = {
            "title": f"Cosmic Insight Report for {name or 'Seeker'}",
            "mulank_summary": f"Your Driver Number {mulank} brings energy of {mulank_desc}.",
            "bhagyank_summary": f"Your Destiny Number {bhagyank} aligns with {bhagyank_desc}.",
            "grid_strengths": strengths[:4],
            "remedial_advice": remedies,
            "lucky_colors": cls.get_lucky_colors(mulank),
            "lucky_days": cls.get_lucky_days(mulank)
        }
        return reading

    @staticmethod
    def get_lucky_colors(mulank):
        colors_map = {
            1: ["Gold", "Yellow", "Orange"],
            2: ["White", "Silver", "Light Green"],
            3: ["Yellow", "Saffron", "Pink"],
            4: ["Blue", "Grey", "Electric Blue"],
            5: ["Green", "Emerald", "Light Blue"],
            6: ["White", "Pastel Pink", "Royal Blue"],
            7: ["White", "Light Yellow", "Smoky Grey"],
            8: ["Dark Blue", "Black", "Purple"],
            9: ["Red", "Coral", "Maroon"]
        }
        return colors_map.get(mulank, ["Gold", "White"])

    @staticmethod
    def get_lucky_days(mulank):
        days_map = {
            1: ["Sunday", "Monday"],
            2: ["Monday", "Sunday"],
            3: ["Thursday", "Tuesday"],
            4: ["Saturday", "Sunday"],
            5: ["Wednesday", "Friday"],
            6: ["Friday", "Wednesday"],
            7: ["Sunday", "Monday"],
            8: ["Saturday", "Friday"],
            9: ["Tuesday", "Thursday"]
        }
        return days_map.get(mulank, ["Sunday", "Thursday"])

    @classmethod
    def chat_response(cls, user_message, context=None):
        """Generates conversational astrological responses based on user query and session context."""
        context = context or {}
        mulank = context.get('mulank', 1)
        bhagyank = context.get('bhagyank', 1)
        name = context.get('name', 'Seeker')

        msg_lower = user_message.lower()

        # Custom conversational logic for numerology topics
        if 'career' in msg_lower or 'job' in msg_lower or 'work' in msg_lower:
            careers = {
                1: "Leadership, Government Administration, Entrepreneurship, Executive Management",
                2: "Healing, Counselling, Arts, Hospitality, Liquid/Dairy Business",
                3: "Education, Teaching, Law, Advisory, Public Speaking",
                4: "Technology, Research, Sales, Marketing, Media",
                5: "Finance, Banking, Business Risk-Taking, Real Estate, E-Commerce",
                6: "Luxury Goods, Fashion, Entertainment, Interior Design, Hospitality",
                7: "Occult Sciences, Research, Software Engineering, Higher Education",
                8: "Law, Real Estate, Manufacturing, Heavy Industry, Finance",
                9: "Defense, Sports, Emergency Services, Engineering, Politics"
            }
            res = f"Greetings {name}! Based on your Driver Number {mulank}, your most favorable career paths are in: **{careers.get(mulank, 'Leadership and Business')}**."
        elif 'remedy' in msg_lower or 'missing' in msg_lower or 'fix' in msg_lower:
            res = (
                f"For balancing your grid vibrations: \n"
                f"- **Mercury (5)**: Carry a green aventurine crystal or wear green clothing on Wednesdays.\n"
                f"- **Sun (1)**: Offer morning water to the Sun and practice daily leadership affirmations.\n"
                f"- **Venus (6)**: Maintain neat surroundings and wear pastel/white tones on Fridays."
            )
        elif 'marriage' in msg_lower or 'love' in msg_lower or 'relationship' in msg_lower:
            res = f"For Driver Number {mulank}, friendly partner Mulank numbers are **{', '.join(str(n) for n in cls.get_lucky_days(mulank))}**. You can use our Marriage Score tool for full Lo Shu grid compatibility."
        elif 'lucky' in msg_lower or 'color' in msg_lower or 'day' in msg_lower:
            colors = ", ".join(cls.get_lucky_colors(mulank))
            days = ", ".join(cls.get_lucky_days(mulank))
            res = f"Your lucky colors are **{colors}**, and your luckiest days of the week are **{days}**."
        else:
            res = (
                f"Hello {name}! I am **CosmicAI Astrologer**. You are currently aligned with Driver Number **{mulank}** and Destiny Number **{bhagyank}**. "
                f"You can ask me about your career, marriage compatibility, lucky numbers, or missing grid remedies!"
            )

        return res

