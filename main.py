import uvicorn


def main() -> None:
    uvicorn.run(
        "python_uv_test:app",
        host="0.0.0.0",
        port=8000,
    )


if __name__ == "__main__":
    main()
