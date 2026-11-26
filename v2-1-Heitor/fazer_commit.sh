#!/usr/bin/env bash
# Commit 1 de 5 (Heitor) - para Mac/Linux: bash fazer_commit.sh
set -e
cd "$(dirname "$0")"
REPO="${TUTOR_REPO:-https://github.com/KaioHenr/TrabIA-4TutorEstudos.git}"
PASTA="$PWD/TrabIA-4TutorEstudos"

if [ -d "$PASTA/.git" ]; then git -C "$PASTA" pull; else git clone "$REPO" "$PASTA"; fi

if [ ! -e "$PASTA/tutor_estudos/contratos.py" ]; then
  echo "[ESPERE] A parte de Samiya ainda não está no GitHub. Espere o aviso e rode de novo."
  exit 1
fi

read -rp "Seu nome de usuário no GitHub: " NOME
read -rp "Seu e-mail do GitHub: " EMAIL
git -C "$PASTA" config user.name "$NOME"
git -C "$PASTA" config user.email "$EMAIL"

if [ -f remover.txt ]; then
  while IFS= read -r alvo; do [ -n "$alvo" ] && git -C "$PASTA" rm -r -q --ignore-unmatch "$alvo"; done < remover.txt
fi
cp -R arquivos/. "$PASTA/"
git -C "$PASTA" add -A
git -C "$PASTA" commit -F mensagem_commit.txt
git -C "$PASTA" push
echo "PRONTO! Commit 1 enviado. Avise o grupo: agora é a vez de Samiya."
