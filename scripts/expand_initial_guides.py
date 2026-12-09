# -*- coding: utf-8 -*-
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\User\ahpal-life")
DATA_PATH = ROOT / "data" / "life_wisdom.json"
BUILD_SCRIPT = ROOT / "src" / "build_life_site.py"

new_items = [
    {
        "slug": "life-02",
        "module": "storage",
        "module_label": "收納整理",
        "title": "抽屜永遠亂成一團？小物件與襪子內衣的格抽分區術",
        "hook": "拉開抽屜就卡住、襪子永遠少一隻？用分格盒定點定位，拿取只要 3 秒！",
        "scene": "臥室抽屜櫃＋微水泥牆面與極簡桌面",
        "duration_minutes": 15,
        "difficulty": "入門必學",
        "canonical_path": "https://life.ahpal.com/guides/life-02.html",
        "summary": "針對抽屜內部深度與寬度做分格規劃，把襪子、貼身衣物、充電線與雜物分區歸位，避免拉開抽屜時互相勾扯卡住。",
        "materials": [
            {"item": "可拼接抽屜分隔盒", "amount": "1 組", "note": "依抽屜高度挑選剛好能蓋上的款式"},
            {"item": "魔鬼氈束線帶", "amount": "10 條", "note": "整理充電線、轉接頭與隨身配件"},
            {"item": "標籤貼紙", "amount": "1 張", "note": "標示各格類別，家人或室友也能照著放"}
        ],
        "steps": [
            "把抽屜內容物全部倒出，先丟棄破洞、鬆緊帶疲乏或半年沒用過的雜物。",
            "量出抽屜內徑長寬與垂直高度，先放入大型分格盒，再填補小格空間。",
            "襪子採捲收或成對折疊直立擺放，線材用束線帶綁好後直立排列方便抽拿。",
            "最後在格緣貼上簡短分類標籤，確認抽屜推拉滑順不卡格。"
        ],
        "pro_tips": [
            "每格只放單一類別物品，不要把零錢、鑰匙與充電線混在同一個大格裡。",
            "留出約 15%～20% 空間，日後新增小物才有緩衝不會再次爆滿。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱計算空間尺寸", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    },
    {
        "slug": "life-03",
        "module": "storage",
        "module_label": "收納整理",
        "title": "60 公分廚房檯面塞爆？垂直層架與調味罐集中收納法",
        "hook": "切菜空間只剩巴掌大？把瓶瓶罐罐送上牆與層架，料理檯面立刻清爽！",
        "scene": "租屋小廚房檯面＋金屬層架與透明調味罐",
        "duration_minutes": 20,
        "difficulty": "進階實作",
        "canonical_path": "https://life.ahpal.com/guides/life-03.html",
        "summary": "針對狹小廚房工作檯面容易被醬油瓶、油罐與砧板占滿的問題，透過高低差層架與高頻率動線配置，釋放備料操作區。",
        "materials": [
            {"item": "免釘膠／卡榫式置物層架", "amount": "1～2 組", "note": "善用垂直高度拉出上下雙層空間"},
            {"item": "統一容量油醬瓶", "amount": "3～4 罐", "note": "瓶身一致更好排整齊，也方便看剩餘量"},
            {"item": "瀝水砧板架", "amount": "1 個", "note": "讓砧板直立通風，不占平放面積"}
        ],
        "steps": [
            "先清空檯面上所有物品，把每天煮飯必用的油、鹽、醬油與常用鍋鏟留在手邊。",
            "少用或備份的乾貨與瓶罐移往櫥櫃或高處收納，降低檯面視覺壓迫。",
            "利用層架把常用調味罐排成一列，瓶口朝外方便單手拿取與蓋回。",
            "保留至少一塊完整平面作為切菜與擺盤區，完成後測試轉身與拿取動線。"
        ],
        "pro_tips": [
            "靠近爐火的油罐要注意與熱源保持安全距離，避免塑膠瓶身受熱變形。",
            "定期擦拭瓶底滴落的油漬，避免油圈黏死在檯面上。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱計算空間尺寸", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    },
    {
        "slug": "life-32",
        "module": "cleaning",
        "module_label": "居家清潔",
        "title": "浴室磁磚縫隙與矽利康發黑？免刷洗去黴敷法與防潮收尾",
        "hook": "磁磚縫黑點怎麼刷都刷不掉？濕敷除黴搭配排風乾燥，浴室亮起來！",
        "scene": "衛浴磁磚牆面＋矽利康邊條與除黴實作區",
        "duration_minutes": 20,
        "difficulty": "零失敗快清",
        "canonical_path": "https://life.ahpal.com/guides/life-32.html",
        "summary": "針對浴室角落與矽利康接縫容易發霉變黑的狀況，先去除表面水分再局部敷上除黴凝膠，最後搭配刮水與通風降低復發速度。",
        "materials": [
            {"item": "廚房紙巾或化妝棉", "amount": "數張", "note": "先吸乾表面水分，讓清潔劑不致被稀釋"},
            {"item": "浴室除黴凝膠或泡沫清潔劑", "amount": "1 罐", "note": "依產品標示使用，切勿混用其他清潔劑"},
            {"item": "浴室刮水刀", "amount": "1 把", "note": "洗完澡順手刮除壁面與地板積水"}
        ],
        "steps": [
            "先用乾布或紙巾把發霉處多餘水珠吸乾，讓清潔成分能直接接觸霉斑。",
            "均勻塗抹或敷上除黴劑，靜置等待約 15～30 分鐘（依產品說明為準）。",
            "以清水充分沖洗乾淨，確保沒有殘留藥劑，再用刮水刀把積水刮除。",
            "開啟抽風機或電風扇加速乾燥，保持浴室地面與牆角乾爽。"
        ],
        "pro_tips": [
            "全程保持空氣流通，戴上手套操作，避免接觸眼睛與皮膚。",
            "每次洗完澡花 1 分鐘刮水與開抽風，比等發黑後大掃除省力許多。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱換算清潔比例", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    },
    {
        "slug": "life-33",
        "module": "cleaning",
        "module_label": "居家清潔",
        "title": "紗窗灰塵與窗溝黑泥怎麼清？不拆紗窗快速除塵流程",
        "hook": "不想拆紗窗又怕灰塵飛整屋？先乾吸再微濕擦，窗溝泥沙一次清光！",
        "scene": "窗邊紗窗與鋁窗滑軌溝槽",
        "duration_minutes": 15,
        "difficulty": "入門必學",
        "canonical_path": "https://life.ahpal.com/guides/life-33.html",
        "summary": "不用把整片紗窗搬進浴室大費周章，先用吸塵器或乾刷吸除浮塵，再用微濕抹布與小刷子處理窗溝積垢，乾淨又不易揚塵。",
        "materials": [
            {"item": "吸塵器或除塵撢", "amount": "1 組", "note": "先吸除乾灰塵，避免遇水變成泥巴"},
            {"item": "超細纖維抹布", "amount": "2 條", "note": "擰到微濕狀態擦拭紗網與窗框"},
            {"item": "舊牙刷或溝槽刷", "amount": "1 支", "note": "刷出窗軌角落卡住的沙粒與落葉"}
        ],
        "steps": [
            "先用吸塵器裝上刷頭，由上往下輕輕吸走紗網上的灰塵與毛絮。",
            "用微濕抹布順著紗網紋路擦拭一遍，把殘留細塵帶走。",
            "用溝槽刷把窗框滑軌裡的沙塵刷集中，再以吸塵器吸除或用濕布擦起。",
            "最後用乾布把窗框與邊角擦乾，推拉窗戶確認滑軌順暢。"
        ],
        "pro_tips": [
            "先乾後濕是關鍵，紗網一碰到水又沾灰塵會變成難清的泥膜。",
            "高樓層或室外窗戶清潔時注意自身安全，避免身體過度探出窗外。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱換算清潔比例", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    },
    {
        "slug": "life-62",
        "module": "gardening",
        "module_label": "盆栽綠化",
        "title": "陽台香草越種越瘦弱？九層塔與薄荷日照修剪摘心法",
        "hook": "香草一直往上抽高、葉子越來越小？學會摘心修剪，分枝變多更好採收！",
        "scene": "陽台日照區＋香草盆栽與修剪工具",
        "duration_minutes": 15,
        "difficulty": "新手友善",
        "canonical_path": "https://life.ahpal.com/guides/life-62.html",
        "summary": "香草植物若只顧著往上長、不適度修剪或日照不足，容易變得細長軟弱。透過摘心修剪刺激側芽生長，讓植株更濃密、採收更永續。",
        "materials": [
            {"item": "園藝剪刀", "amount": "1 把", "note": "使用前先擦拭消毒，切口平整不傷莖"},
            {"item": "透氣培養土", "amount": "適量", "note": "盆土下沉時適度補土並確保排水孔暢通"},
            {"item": "植物營養液或緩釋肥", "amount": "適量", "note": "生長期薄肥施用，避免一次過量"}
        ],
        "steps": [
            "觀察植株生長高度與日照位置，把香草移到有充足散射光或適當日照處。",
            "找到莖節上方約 0.5～1 公分處下剪進行『摘心』，促進兩側側芽萌發。",
            "剪除底部發黃、枯萎或過密遮光的葉片，增加盆內通風度。",
            "修剪後維持表土微乾再澆水，避免盆底長期積水導致爛根。"
        ],
        "pro_tips": [
            "薄荷走莖生長速度快，建議獨立種一盆，才不會搶走其他香草的空間。",
            "開花會消耗植株養分讓葉片變老，料理用香草看到花苞可適度修剪。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱查看生活小工具", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    },
    {
        "slug": "life-63",
        "module": "gardening",
        "module_label": "盆栽綠化",
        "title": "室內綠植黃葉掉葉怎麼救？澆水頻率判斷與換氣補光技巧",
        "hook": "室內盆栽突然一直掉葉？先別急著狂澆水，搞懂『悶與濕』才是關鍵！",
        "scene": "室內客廳／書桌旁綠植角落",
        "duration_minutes": 15,
        "difficulty": "新手友善",
        "canonical_path": "https://life.ahpal.com/guides/life-63.html",
        "summary": "室內植栽黃葉掉葉常見原因在於光線不足、空氣不流通或澆水過頻。透過手指測土濕度與調整擺放位置，幫綠植穩住狀態。",
        "materials": [
            {"item": "手指或土壤濕度計", "amount": "1 組", "note": "判斷土表下 2～3 公分是否已經變乾"},
            {"item": "修剪剪刀", "amount": "1 把", "note": "剪除已經枯黃掉落的葉片，保持盆面清爽"},
            {"item": "底盤", "amount": "1 個", "note": "澆水後底盤多餘積水務必倒掉"}
        ],
        "steps": [
            "先檢查盆土濕度：若土還很濕卻掉葉，先停水並加強通風，避免根部悶壞。",
            "剪掉發黃枯萎的葉片，減少養分無效消耗並降低病蟲害藏匿機率。",
            "把盆栽移往靠近窗邊明亮處，但避開冷氣出風口直吹與正午烈日曝曬。",
            "等表土明顯轉乾後再澆透，並記得把底盤多餘的水倒掉。"
        ],
        "pro_tips": [
            "冷氣房或暖氣房空氣較乾燥，葉面偶爾輕噴水霧或注意保濕，但別讓盆土積水。",
            "剛帶回家的植物先給 1～2 週適應期，不要立刻換盆或猛施肥。"
        ],
        "tool_cta": {"label": "前往雅寶工具箱查看生活小工具", "url": "https://tools.ahpal.com"},
        "youtube_id": "",
        "prev_item": None,
        "next_item": None
    }
]


def main() -> int:
    book = json.loads(DATA_PATH.read_text(encoding="utf-8-sig"))
    items = book.get("items", [])
    existing_slugs = {it.get("slug") for it in items}

    added = 0
    for ni in new_items:
        if ni["slug"] not in existing_slugs:
            items.append(ni)
            existing_slugs.add(ni["slug"])
            added += 1

    module_order = {"storage": 0, "cleaning": 1, "gardening": 2}
    items.sort(key=lambda x: (module_order.get(x.get("module", ""), 9), x.get("slug", "")))
    book["items"] = items

    DATA_PATH.write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] 新增 {added} 篇指南，目前總計 {len(items)} 篇")

    res = subprocess.run([sys.executable, "-X", "utf8", str(BUILD_SCRIPT)], cwd=str(ROOT))
    return res.returncode


if __name__ == "__main__":
    raise SystemExit(main())