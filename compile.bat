pip install pyinstaller
pyinstaller main.py --onefile --noconsole --add-data "imgs;imgs" --add-data "libs;libs" --add-data "apps;apps" --add-data "osConf.json;." --add-data "osInfo.json;." --name GrushOs
echo done (:
pause
