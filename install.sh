rogramas=("python" "git")
pips=("requests" "json" "holehe", "pyfiglet")

depend="bash"
caminho="config/app/depend.txt"

for programa in "${programas[@]}"; do
    if ! command -v "$programa" &> /dev/null; then
       echo "instalando $programa"
       pkg install "$programa" -y
    else
       echo "instalado $programa"
   fi
done
for pip in "${pips[@]}"; do
    if pip show "$pip" &> /dev/null; then
       echo "pip instalado"
    else
       echo "instalando $pip"
       pip install "$pip"
    fi
done

$depend $caminho
