import logging
import sys
import unittest

logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("tournament_app.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)
    ]
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def determine_winner(match: dict) -> str:
    try:
        if match.get("status") == "Pending":
            return "Not Started"
        score_a = match["score_a"]
        score_b = match["score_b"]
        if score_a > score_b:
            return match["team_a"]
        elif score_b > score_a:
            return match["team_b"]
        else:
            return "Draw"
    except KeyError as e:
        logging.error(f"Dữ liệu trận đấu bị thiếu trường dữ liệu cốt lõi: {e}")
        return "Error"

def display_matches(match_list: list):
    logging.info("User viewed the match list.")
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    for match in match_list:
        try:
            score_str = f"{match['score_a']}-{match['score_b']}"
            print(f"{match['match_id']:<10} | {match['team_a']:<15} | {match['team_b']:<15} | {score_str:<7} | {match['status']}")
        except KeyError as e:
            print(f"[LỖI ĐỮ LIỆU]: Trận đấu thiếu trường thông tin quan trọng {e}")

def add_match(match_list: list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return
    for match in match_list:
        if match.get("match_id") == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return
    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()
    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")

def update_score(match_list: list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    while True:
        try:
            score_a_str = input("Nhập điểm Đội A: ").strip()
            score_a = int(score_a_str)
            if score_a < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_a}")
                continue
            break
        except ValueError:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{score_a_str}'")
    while True:
        try:
            score_b_str = input("Nhập điểm Đội B: ").strip()
            score_b = int(score_b_str)
            if score_b < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_b}")
                continue
            break
        except ValueError:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: invalid literal for int() with base 10: '{score_b_str}'")
    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        if confirm != 'y':
            target_match["score_a"] = score_a
            target_match["score_b"] = score_b
            target_match["status"] = "Pending"
            print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id} (Trạng thái: Pending).")
            logging.info(f"Match {match_id} score updated but remains Pending.")
            return
    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = "Completed"
    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")

def generate_report(match_list: list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            winner_text = f"Kết quả: {winner}" if winner != "Draw" else "Kết quả: Hòa"
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | {winner_text}")
            completed_count += 1
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")

def run_menu():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            logging.info("System shutting down. Program closed.")
            print("Cảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
            logging.warning("Invalid menu choice selected")

class TestTournamentLogic(unittest.TestCase):
    def test_team_a_wins(self):
        match_data = {
            "match_id": "M01", "team_a": "T1", "team_b": "GenG",
            "score_a": 2, "score_b": 0, "status": "Completed"
        }
        self.assertEqual(determine_winner(match_data), "T1")

    def test_draw_match(self):
        match_data = {
            "match_id": "M02", "team_a": "JDG", "team_b": "BLG",
            "score_a": 1, "score_b": 1, "status": "Completed"
        }
        self.assertEqual(determine_winner(match_data), "Draw")

    def test_pending_match(self):
        match_data = {
            "match_id": "M03", "team_a": "G2", "team_b": "FNC",
            "score_a": 0, "score_b": 0, "status": "Pending"
        }
        self.assertEqual(determine_winner(match_data), "Not Started")

if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestTournamentLogic)
    runner = unittest.TextTestRunner(verbosity=0)
    test_result = runner.run(suite)
    if test_result.wasSuccessful():
        run_menu()













