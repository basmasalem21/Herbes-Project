
import json
import re
from config import PARENT_METADATA_PATH

#***************Chapters names and aliases*****************************************************************************

# Making reference
herbs = [
    ("العسل", 19),
    ("الثوم", 32),
    ("البصل", 40),
    ("الحبة السوداء", 51),
    ("البابونج (الأقحوان)", 62),
    ("البقدونس", 65),
    ("الملح (التمر)", 67),
    ("طلع النخيل", 69),
    ("الترمس", 70),
    ("التوت", 72),
    ("التمر الهندي (الحمص)", 74),
    ("التيلو (الزيزفون)", 76),
    ("التين", 78),
    ("الجرجير", 80),
    ("الجزر الأصفر (الجزر التمري)", 82),
    ("الجوافة", 84),
    ("جوز الطيب", 86),
    ("الجميز", 87),
    ("حب العزيز", 89),
    ("الهيل (الحبهان)", 90),
    ("الحناء", 91),
    ("الحنسل", 93),
    ("الحلبة", 94),
    ("الحمص", 97),
    ("الخبيزة", 99),
    ("الخروب", 101),
    ("الخروع", 103),
    ("الخردل الأبيض", 105),
    ("الخزامى", 107),
    ("الخس", 109),
    ("الخلة", 111),
    ("الخوخ", 113),
    ("الخولنجان", 114),
    ("الخيار", 115),
    ("الدوم", 117),
    ("الراوند", 118),
    ("الرع رع أيوب", 120),
    ("الرمان", 121),
    ("الزربيح", 123),
    ("الزعتر", 124),
    ("الزعفران", 126),
    ("الزنجبيل", 128),
    ("الزيتون", 130),
    ("السذاب", 131),
    ("السحلب", 133),
    ("السفرجل", 134),
    ("السلق", 136),
    ("السمسم", 138),
    ("السنط (السيسيبان)", 139),
    ("الشبت", 141),
    ("الذرة", 143),
    ("الشمر", 145),
    ("الشيح", 147),
    ("الصبار", 148),
    ("الصفصاف", 150),
    ("العشار (عرق الذهب)", 152),
    ("العرعر", 154),
    ("العرقسوس", 156),
    ("عروق الصباغين", 158),
    ("العشبة", 159),
    ("غذاء ملكات النحل", 161),
    ("الفجل", 163),
    ("الفلفل الأسود", 165),
    ("الفلفل الأحمر (الشطة)", 166),
    ("الفلية", 167),
    ("القرفة", 168),
    ("قصب الزريرة", 171),
    ("قصب السكر", 172),
    ("القنطريون", 173),
    ("الكافور", 175),
    ("الكبريت النباتي", 177),
    ("الكتان", 178),
    ("الكرات", 180),
    ("الكراوية", 181),
    ("الكرفس", 183),
    ("الكركدية (الكوجاراتي)", 185),
    ("الكركم", 187),
    ("الكرنب", 188),
    ("الكزبرة", 189),
    ("الكمون", 191),
    ("كيس الراعي", 193),
    ("اللبان الذكر (اللبان الشحري)", 195),
    ("الحلاح", 197),
    ("الليمون", 198),
    ("لسان الحمل (آذان الجدي)", 201),
    ("المحلب", 203),
    ("المر", 204),
    ("المريمية", 206),
    ("المشمش", 208),
    ("المصطكى (المستكة)", 209),
    ("الميعة", 210),
    ("النبق", 211),
    ("النعناع البلدي", 212),
    ("الهليلج", 214),
    ("الهليون", 215),
    ("الشيكوريا", 217),
    ("الهندي الشعير", 219),
    ("الينسون", 220),
    ("دليل العلاج بالأعشاب", 222)
]


# Manual aliases
manual_aliases = {
    "العسل": ["عسل النحل"],
    "الحبة السوداء": ["حبة البركة"],
    "التيلو": ["تيليو"],
    "الكوركم":["الكركم"],
    "الثوم":["التوم","توم"],
    "التمر الهندي":["تمر هندي"]
}


#***************remove_definite_article Function*****************************************************************************


#remove (ال) from arabic words
def remove_definite_article(word):
    if word.startswith("ال"):
        return word[2:]

    if word.startswith("الأ"):
        return word[3:]

    return word




#***************Making_Parent_Matedata*****************************************************************************

def Making_Parent_Matedata(herbs=herbs):
  parent_metadata = {}

  for i, (name, start_page) in enumerate(herbs):

      # تحديد نهاية الفصل
      if i + 1 < len(herbs):
          end_page = herbs[i + 1][1] - 1
      else:
          end_page = 238

      # Initialize aliases
      aliases = []

      # Extract name and alias from parentheses
      match = re.search(r'\((.*?)\)', name)

      if match:
          # Remove parentheses from canonical name
          parent_name = re.sub(r'\s*\(.*?\)', '', name).strip()

          # Extract alias
          alias = match.group(1).strip()

          aliases.append(alias)

          aliases.append(remove_definite_article(alias))

      

      else:
          parent_name = name.strip()

      # Add canonical name without ال as an alias
      if parent_name.startswith("ال") or parent_name.startswith("الأ"):
        aliases.append(remove_definite_article(parent_name))

      # Add manual aliases
      aliases.extend(manual_aliases.get(parent_name, []))

      # Remove duplicates
      aliases = list(dict.fromkeys(aliases))

      # Save metadata
      parent_metadata[parent_name] = {
          "parent_name": parent_name,
          "start_page": start_page,
          "end_page": end_page,
          "aliases": aliases
      }
  return parent_metadata

#***************saving Parent_Metadata in path*****************************************************************************

def save_parent_metadata(path,data):

  with open(path, "w", encoding="utf-8") as f:
      json.dump(data, f, ensure_ascii=False, indent=4)
  print(f"successfully saved parent_metadata in {path}")


#***************Testing Functions*****************************************************************************


parent_matadata=Making_Parent_Matedata()
save_parent_metadata(PARENT_METADATA_PATH,parent_matadata)




