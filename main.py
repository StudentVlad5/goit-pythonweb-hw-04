import asyncio
import logging
import argparse
import os
from aiopath import AsyncPath
from shutil import copy2

# Налаштування логування
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

async def copy_file(file_path: AsyncPath, output_folder: AsyncPath):
    try:
        # Отримуємо розширення файлу (без крапки)
        extension = file_path.suffix.lower().replace('.', '') or 'no_extension'
        target_dir = output_folder / extension
        
        # Створюємо підпапку, якщо вона не існує
        await target_dir.mkdir(parents=True, exist_ok=True)
        
        # Копіюємо файл
        target_path = target_dir / file_path.name
        # Оскільки shutil.copy2 блокуючий, виконуємо його в окремому потоці
        await asyncio.to_thread(copy2, file_path, target_path)
        logger.info(f"Скопійовано: {file_path.name} до {extension}")
    except Exception as e:
        logger.error(f"Помилка при копіюванні {file_path}: {e}")

async def read_folder(source_folder: AsyncPath, output_folder: AsyncPath):
    tasks = []
    try:
        async for item in source_folder.rglob('*'):
            if await item.is_file():
                tasks.append(copy_file(item, output_folder))
        
        if tasks:
            await asyncio.gather(*tasks)
        else:
            logger.warning("Файлів для копіювання не знайдено.")
    except Exception as e:
        logger.error(f"Помилка при читанні папки: {e}")

async def main():
    parser = argparse.ArgumentParser(description="Асинхронне сортування файлів.")
    parser.add_argument("--source", type=str, help="Вихідна папка")
    parser.add_argument("--output", type=str, help="Цільова папка")
    
    args = parser.parse_args()

    source_dir = AsyncPath(args.source or os.getenv("SOURCE_FOLDER", "./source"))
    output_dir = AsyncPath(args.output or os.getenv("OUTPUT_FOLDER", "./output"))

    logger.info(f"Старт обробки: {source_dir} -> {output_dir}")
    await read_folder(source_dir, output_dir)
    logger.info("Обробка завершена.")

if __name__ == "__main__":
    asyncio.run(main())