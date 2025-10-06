@echo off
REM -------------------------------------------------
REM Preparar proyecto Django usando migraciones existentes
REM -------------------------------------------------

REM 1️⃣ Activar entorno virtual
echo Activando entorno virtual...
call venv\Scripts\activate

REM 2️⃣ Verificar que manage.py existe
if not exist "manage.py" (
    echo ERROR: manage.py no encontrado en esta carpeta.
    pause
    exit /b
)

REM 3️⃣ Verificar que core/models.py existe
if not exist "core\models.py" (
    echo ERROR: core/models.py no encontrado.
    pause
    exit /b
)

REM 4️⃣ Aplicar migraciones existentes
echo Aplicando migraciones existentes...
python manage.py migrate

REM 5️⃣ Finalizado
echo.
echo Migraciones aplicadas correctamente. Proyecto listo para ejecutar.
echo Para correr el servidor: python manage.py runserver
pause
