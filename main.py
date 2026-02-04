# 31. Onlayn kurslar

class Course:
    def __init__(self, name, hours):
        self.name = name           # kurs nomi
        self.hours = hours         # umumiy soatlar soni

    def total_hours(self):
        """Kursning davomiyligi (soat)"""
        return self.hours

    def __str__(self):
        return f"{self.name:18} | {self.hours:4} soat"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class ProgrammingCourse(Course):
    def __str__(self):
        return f"💻 {self.name:16} → {self.hours:3} soat"


class DesignCourse(Course):
    def __str__(self):
        return f"🎨 {self.name:16} → {self.hours:3} soat"


# Qo‘shimcha misollar uchun (foydali bo‘lishi mumkin)
class MarketingCourse(Course):
    def __str__(self):
        return f"📈 {self.name:16} → {self.hours:3} soat"


class LanguageCourse(Course):
    def __str__(self):
        return f"🗣️ {self.name:16} → {self.hours:3} soat"


# --------------------------------------------------
# Barcha kurslar va umumiy soatlarni chiqarish
# --------------------------------------------------

def show_courses_progress(courses):
    print("\n" + "═" * 60)
    print("       ONLAYN KURSLAR — O‘QUV SOATLARI HISOBI       ".center(60))
    print("═" * 60)
    print("Kurs nomi                     Soatlar")
    print("─" * 60)

    total_hours_all = 0

    for course in courses:
        print(course)
        total_hours_all += course.total_hours()

    print("─" * 60)
    print(f"JAMI O‘QILGAN / REJALASHTIRILGAN SOATLAR:     {total_hours_all:4} soat")
    print("═" * 60 + "\n")


# Test ma'lumotlari
kurslar = [
    ProgrammingCourse("Python for Beginners", 42),
    DesignCourse("UI/UX Design Fundamentals", 28),
    ProgrammingCourse("JavaScript + React", 55),
    DesignCourse("Graphic Design Masterclass", 35),
    MarketingCourse("Digital Marketing 2025", 40),
    LanguageCourse("Ingliz tili – Intermediate", 60),
]

show_courses_progress(kurslar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol kurslaringiz:\n")
misol_kurslar = [
    ProgrammingCourse("Dasturlash", 40),
    DesignCourse("Dizayn", 30),
]

show_courses_progress(misol_kurslar)
