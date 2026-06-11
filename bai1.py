data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")      
]

def calculate_kda(kills, deaths, assists):
    """Hàm chuyên biệt để tính toán chỉ số KDA"""
    return (kills + assists) / deaths

def display_kda_rankings(player_stats_list):
    """Hàm xử lý nghiệp vụ chính và hiển thị danh sách"""
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player in player_stats_list:
        name = player[0]
        raw_kills = player[1]
        raw_deaths = player[2]
        raw_assists = player[3]
        
        try:
            kills = int(raw_kills)
            deaths = int(raw_deaths)
            assists = int(raw_assists)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")
    
    
    
display_kda_rankings(data)