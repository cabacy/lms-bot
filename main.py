import asyncio
import sys
from bot import start_bot

def main():
    try:
        asyncio.run(start_bot())
    except KeyboardInterrupt:
        print("\n⏹ Бот остановлен вручную.")
    except Exception as e:
        print(f"💥 Критическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()