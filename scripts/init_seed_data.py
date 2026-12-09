# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(r"C:\Users\User\ahpal-life")
DATA_PATH = ROOT / "data" / "life_wisdom.json"

seed = {
    "site_title": "雅寶生活智慧網",
    "site_subtitle": "收納整理 × 居家清潔 × 盆栽綠化｜極簡高效率生活實戰庫",
    "base_url": "https://life.ahpal.com",
    "modules": [
        {
            "id": "storage",
            "name": "模組一：收納整理",
            "range": "01–30",
            "persona": "無袖短版鼠尾草綠機能旗袍顧問",
            "tagline": "租屋小空間垂直擴容與模組化分區術"
        },
        {
            "id": "cleaning",
            "name": "模組二：居家清潔",
            "range": "31–60",
            "persona": "黑T機能背心咖啡廳主理人",
            "tagline": "零死角去油除垢與浴室防黴快清配方"
        },
        {
            "id": "gardening",
            "name": "模組三：盆栽綠化",
            "range": "61–90",
            "persona": "雙顧問輪替實作",
            "tagline": "陽台微景觀、多肉爆盆與香草循環養護"
        }
    ],
    "items": [
        {
            "slug": "life-01",
            "module": "storage",
            "module_label": "收納整理",
            "title": "租屋 3 坪衣櫃塞進 100 件衣服的垂直分區邪術",
            "hook": "衣櫃永遠炸開？只靠抽屜隔板＋統一生衣架，容量直接翻倍！",
            "scene": "微水泥牆面＋金屬層架與透明壓克力收納盒",
            "duration_minutes": 15,
            "difficulty": "入門必學",
            "canonical_path": "https://life.ahpal.com/guides/life-01.html",
            "summary": "針對小坪數租屋族的標準單門／雙門衣櫃，透過『上掛短版、中層抽屜格、下層壓克力箱』三段式垂直分區，徹底解決換季找衣服翻亂的痛點。",
            "materials": [
                {"item": "超薄植絨防滑衣架", "amount": "30 支", "note": "統一肩線高度，節省 40% 橫向掛桿空間"},
                {"item": "可調式蜂巢抽屜隔板", "amount": "2 組", "note": "讓 T 恤與貼身衣物直立抽拿不倒塌"},
                {"item": "透明壓克力掀蓋收納箱", "amount": "3 個", "note": "放置換季厚衣，一眼看清內容物"},
                {"item": "伸縮層板隔架", "amount": "1 組", "note": "榨乾衣櫃最上方 25 公分死角"}
            ],
            "steps": [
                "先全數清空並淘汰一年未穿衣物，依『長版大衣、短版上衣、下著』分類。",
                "掛桿區改用統一超薄衣架並由長到短排列，下方騰出的三角形空間剛好塞入抽屜盒。",
                "T 恤與褲款改用『口袋直立摺法』放進蜂巢隔板，抽拿任何一件都不會弄亂整排。",
                "最上層加裝伸縮隔架搭配透明壓克力箱，貼上極簡標籤收放換季寢具與外套。"
            ],
            "pro_tips": [
                "衣架方向與顏色務必統一，視覺雜訊減少一半，每天挑衣服快 3 分鐘。",
                "換季箱內放一片食品級乾燥劑或竹炭包，台灣潮濕氣候也不怕發霉。"
            ],
            "tool_cta": {"label": "前往雅寶工具箱計算空間尺寸", "url": "https://tools.ahpal.com/"},
            "youtube_id": "",
            "prev_item": None,
            "next_item": None
        },
        {
            "slug": "life-31",
            "module": "cleaning",
            "module_label": "居家清潔",
            "title": "陳年抽油煙機與瓦斯爐重油污 10 分鐘溶解配方",
            "hook": "別再用鋼刷硬刮傷塗層！廚房紙巾濕敷兩樣神物，油垢整片滑下來。",
            "scene": "不鏽鋼料理台＋LED 燈條照明流理台",
            "duration_minutes": 12,
            "difficulty": "零失敗快清",
            "canonical_path": "https://life.ahpal.com/guides/life-31.html",
            "summary": "利用過碳酸鈉與小蘇打的鹼性乳化原理，搭配溫水濕敷法，免費力刷洗即可瓦解灶台與濾網上的黏膩黃垢。",
            "materials": [
                {"item": "過碳酸鈉（活氧漂白粉）", "amount": "2 大匙", "note": "搭配 50°C 溫水溶解效果最佳"},
                {"item": "廚房厚紙巾", "amount": "6 張", "note": "用來吸附清潔液貼合垂直壁面"},
                {"item": "中性洗碗精", "amount": "數滴", "note": "增強界面活性與去油速度"},
                {"item": "超細纖維抹布", "amount": "2 條", "note": "一濕一乾擦拭不留水痕"}
            ],
            "steps": [
                "將 2 大匙過碳酸鈉倒入 500ml 50°C 溫水中攪拌至完全溶解，加入 3 滴洗碗精。",
                "把廚房紙巾浸濕後直接平貼在油污牆面與爐具周圍，靜置濕敷 10 分鐘。",
                "撕下紙巾順手帶走軟化的厚重油垢，濾網則直接浸泡在剩餘溫水盆中 10 分鐘。",
                "最後用清水濕抹布擦兩遍，再用乾布擦亮不鏽鋼表面即恢復金屬光澤。"
            ],
            "pro_tips": [
                "過碳酸鈉切勿與鹽酸或漂白水混用，且使用時保持抽油煙機或窗戶通風。",
                "鋁製濾網避免長時間高濃度浸泡，10 分鐘內沖淨可防止表面氧化變暗。"
            ],
            "tool_cta": {"label": "前往雅寶工具箱換算清潔比例", "url": "https://tools.ahpal.com/"},
            "youtube_id": "",
            "prev_item": None,
            "next_item": None
        },
        {
            "slug": "life-61",
            "module": "gardening",
            "module_label": "盆栽綠化",
            "title": "陽台多肉植物徒長救星：7 天換盆修根爆盆指南",
            "hook": "多肉越養越瘦高、葉片軟爛？抓對顆粒土比例與修根節奏，一週重回飽滿！",
            "scene": "極簡水泥盆器＋陽台漫射自然光角落",
            "duration_minutes": 20,
            "difficulty": "新手友善",
            "canonical_path": "https://life.ahpal.com/guides/life-61.html",
            "summary": "針對台灣高溫高濕陽台環境，調整多肉介質排水透氣比（顆粒 7：泥炭 3），透過修除老根與乾土上盆，讓根系快速重新抓土。",
            "materials": [
                {"item": "赤玉土＋鹿沼土混合顆粒", "amount": "7 份", "note": "確保梅雨季與夏季高溫不積水爛根"},
                {"item": "細泥炭土", "amount": "3 份", "note": "提供初期保水與微量養分"},
                {"item": "透氣紅陶盆或水泥盆", "amount": "1 個", "note": "底部務必具備大排水孔"},
                {"item": "緩釋型長效肥", "amount": "少許", "note": "拌入中層介質避免直接接觸根部"}
            ],
            "steps": [
                "脫盆後輕輕抖掉舊土，用消毒剪刀修掉發黑枯乾的老根，保留健康白色主根。",
                "將修根後的多肉放在陰涼通風處晾根 1～2 天，等傷口完全乾燥癒合。",
                "盆底先鋪一層大顆粒發泡煉石防積水，填入 7:3 混合介質並植入植株。",
                "上盆後前 3 天先不澆水，放散射光通風處緩苗，第 4 天再沿盆邊澆透。"
            ],
            "pro_tips": [
                "澆水口訣『乾透澆透』，用手掂盆子明顯變輕再澆，切忌天天噴水在葉心。",
                "夏季正午陽光過強時加拉一層 50% 遮陽網，可避免葉片曬傷化水。"
            ],
            "tool_cta": {"label": "前往雅寶工具箱查看生活小工具", "url": "https://tools.ahpal.com/"},
            "youtube_id": "",
            "prev_item": None,
            "next_item": None
        }
    ]
}

DATA_PATH.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"[OK] 已寫入初始資料：{DATA_PATH}")