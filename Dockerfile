FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:0.12.21 /uv /uvx /bin/

WORKDIR /work
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY RiskStudy.ipynb create_study.sh ./

EXPOSE 9999
CMD ["uv", "run", "--locked", "jupyter", "lab", "--ip=0.0.0.0", "--port=9999", "--no-browser", "--allow-root"]
