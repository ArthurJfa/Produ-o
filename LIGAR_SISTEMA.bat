@echo off
title ERP PRODUCAO - SERVIDOR ATIVO
echo Iniciando o sistema de controle de producao...
call .venv\Scripts\activate
streamlit run main.py --server.address 0.0.0.0
pause