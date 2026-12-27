# Sandbox for learner code: one throwaway container per run.
# The server starts it with no network, a read-only root, an unprivileged
# user, all capabilities dropped and memory/CPU/process limits.
FROM python:3.12-slim
RUN pip install --no-cache-dir numpy==2.2.* pandas==2.2.* scikit-learn==1.6.* \
 && rm -rf /root/.cache
# pytest for Module 16 (Professional Python Development)
RUN pip install --no-cache-dir pytest==8.* && rm -rf /root/.cache
COPY run.py /runner/run.py
USER 65534:65534
WORKDIR /tmp
ENTRYPOINT ["python", "-I", "-X", "utf8", "-B", "/runner/run.py"]
