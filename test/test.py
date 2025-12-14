#!/usr/bin/env python3

import asyncio
import sys

stop_flag = False 

def check_stdin():
    """입력 데이터가 준비되었을 때 이벤트 루프에 의해 호출됩니다."""
    global stop_flag
    
    try:
        # 🚨 수정: 내부 _ready 확인 로직을 제거하고 바로 데이터를 읽습니다.
        # 콜백이 호출되었다는 것은 데이터가 준비되었음을 의미합니다.
        line = sys.stdin.readline() 
        
        if line:
            print("\n🚨 키보드 입력 감지! 무한 루프를 종료합니다.")
            stop_flag = True
        
    except EOFError:
        stop_flag = True
    except Exception as e:
        print(f"입력 오류 발생: {e}")
        stop_flag = True

async def infinite_one_printer():
    global stop_flag
    
    if sys.platform != 'win32' and sys.stdin.isatty():
        import termios, tty
        old_settings = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno()) # 입력 즉시 처리 설정
        print("💡 터미널 모드 설정 완료. Enter 없이도 입력 즉시 감지될 수 있습니다.")

    print("🔥 1을 계속 출력합니다. 아무 키나 누른 후 Enter를 누르거나 Ctrl+C로 종료하세요.")
    
    loop = asyncio.get_running_loop()
    # add_reader는 fileno()를 사용하여 파일 디스크립터를 감시합니다.
    loop.add_reader(sys.stdin.fileno(), check_stdin)
    
    while not stop_flag:
        print(1, end=' ', flush=True) 
        await asyncio.sleep(0.1) 

    loop.remove_reader(sys.stdin.fileno())
    print("\n--- 프로그램 종료 ---")
    loop.stop()

if __name__ == "__main__":
    try:
        asyncio.run(infinite_one_printer())
    except KeyboardInterrupt:
        print("\n프로그램이 수동으로 중단되었습니다.")
    # 🚨 주의: tty 설정을 복원하는 로직을 추가하는 것이 좋습니다.

