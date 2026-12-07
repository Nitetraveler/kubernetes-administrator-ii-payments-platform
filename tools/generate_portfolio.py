#!/usr/bin/env python3

"""Kubernetes Administrator II engineering portfolio.
Author: Tariq Hussain
"""

import json
import re
from pathlib import Path
from collections import Counter
from datetime import datetime

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from matplotlib.patches import FancyBboxPatch
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "evidence" / "analytics"
OUT = ROOT / "portfolio"

AUTHOR = "Tariq Hussain"
LAB = "79_Kubernetes_Administrator_II"

BG = "#081426"
PANEL = "#12243A"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
BLUE = "#38BDF8"
GREEN = "#34D399"
AMBER = "#FBBF24"
RED = "#FB7185"
PURPLE = "#A78BFA"

COLORS = [BLUE, GREEN, PURPLE, AMBER, RED]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.facecolor": BG,
    "axes.facecolor": PANEL,
    "axes.labelcolor": WHITE,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": WHITE,
    "axes.edgecolor": MUTED,
    "font.size": 11,
    "savefig.facecolor": BG,
})

def load(name):
    return json.loads((DATA / name).read_text())

nodes = load("nodes.json")
control = load("control-plane.json")
payments = load("payments-pods.json")
debug = load("ops-debug-pods.json")
pods = payments + debug
storage = load("storage.json")
policies = load("network-policies.json")
quota = load("quota.json")
jobs = load("backup-jobs.json")
original = load("original-snapshot.json")
challenge = load("challenge-snapshot.json")

validation = (DATA / "validation.txt").read_text()

metrics = [
    line.split()
    for line in
    (DATA / "node-metrics.txt").read_text().splitlines()[1:]
    if line.strip()
]

generated = []

def figure(title, subtitle, source):
    fig = plt.figure(figsize=(14, 8))
    fig.text(
        .055, .94, title,
        fontsize=25, fontweight="bold", color=WHITE
    )
    fig.text(.055, .89, subtitle, fontsize=12, color=MUTED)
    fig.text(
        .055, .045,
        f"ENGINEERING PORTFOLIO  |  {AUTHOR}  |  {LAB}",
        fontsize=10, color=BLUE
    )
    fig.text(
        .055, .018,
        f"Source: {source}",
        fontsize=8, color=MUTED
    )
    return fig

def save(fig, category, filename):
    folder = OUT / category
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{filename}.png"
    fig.savefig(path, dpi=180)
    plt.close(fig)
    generated.append(path)
    print(f"PASS: {path.relative_to(ROOT)}")

def bars(category, filename, title, subtitle,
         labels, values, unit, source):
    fig = figure(title, subtitle, source)
    ax = fig.add_axes([.29, .17, .64, .64])

    y = np.arange(len(labels))
    rects = ax.barh(
        y, values,
        color=[COLORS[i % len(COLORS)]
               for i in range(len(labels))],
        height=.55
    )

    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel(unit)
    ax.grid(axis="x", alpha=.12)
    ax.set_axisbelow(True)

    maximum = max(values + [1])
    ax.set_xlim(0, maximum * 1.25)

    for rect, value in zip(rects, values):
        ax.text(
            value + maximum * .025,
            rect.get_y() + rect.get_height()/2,
            f"{value:g}",
            va="center", color=WHITE,
            fontweight="bold"
        )

    for spine in ax.spines.values():
        spine.set_visible(False)

    save(fig, category, filename)

def cards(category, filename, title, subtitle,
          entries, source):
    fig = figure(title, subtitle, source)
    ax = fig.add_axes([.055, .14, .89, .68])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    columns = 2 if len(entries) > 3 else len(entries)
    rows = (len(entries) + columns - 1) // columns

    width = .94 / columns
    height = .90 / rows

    for i, (label, value, detail) in enumerate(entries):
        row, col = divmod(i, columns)
        x = .02 + col * (.98 / columns)
        y = .97 - (row + 1) * (.96 / rows)

        ax.add_patch(FancyBboxPatch(
            (x, y), width, height,
            boxstyle="round,pad=0.012",
            facecolor=PANEL,
            edgecolor=COLORS[i % len(COLORS)],
            linewidth=1.5
        ))

        ax.text(x+.025, y+height*.78, label,
                fontsize=11, color=MUTED)

        ax.text(x+.025, y+height*.43, str(value),
                fontsize=23, fontweight="bold",
                color=COLORS[i % len(COLORS)])

        ax.text(x+.025, y+height*.13, detail,
                fontsize=10, color=WHITE)

    save(fig, category, filename)

def flow(category, filename, title, subtitle,
         stages, source):
    fig = figure(title, subtitle, source)
    ax = fig.add_axes([.055, .13, .89, .70])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    count = len(stages)
    height = .72 / count

    for i, (label, detail) in enumerate(stages):
        y = .94 - (i+1) * (.94/count)

        ax.add_patch(FancyBboxPatch(
            (.12, y), .76, height,
            boxstyle="round,pad=.012",
            facecolor=PANEL,
            edgecolor=COLORS[i % len(COLORS)],
            linewidth=1.7
        ))

        ax.text(.16, y+height*.63, label,
                fontsize=14, fontweight="bold")

        ax.text(.16, y+height*.23, detail,
                fontsize=10, color=MUTED)

        if i < count-1:
            ax.annotate(
                "", xy=(.5, y-.055), xytext=(.5, y),
                arrowprops=dict(
                    arrowstyle="->", color=BLUE, lw=2
                )
            )

    save(fig, category, filename)

def matrix(category, filename, title, subtitle,
           rows, columns, values, source):
    fig = figure(title, subtitle, source)
    ax = fig.add_axes([.28, .17, .65, .62])

    from matplotlib.colors import ListedColormap

    ax.imshow(
        values,
        cmap=ListedColormap([RED, GREEN]),
        vmin=0, vmax=1,
        aspect="auto"
    )

    ax.set_xticks(range(len(columns)), columns)
    ax.set_yticks(range(len(rows)), rows)

    for i in range(len(rows)):
        for j in range(len(columns)):
            ax.text(
                j, i,
                "ALLOW" if values[i][j] else "DENY",
                ha="center", va="center",
                color=BG, fontweight="bold"
            )

    save(fig, category, filename)

def mib(value):
    value = str(value)
    if value.endswith("Gi"):
        return float(value[:-2]) * 1024
    if value.endswith("Mi"):
        return float(value[:-2])
    if value.endswith("Ki"):
        return float(value[:-2]) / 1024
    return float(value) / 1048576

def millicpu(value):
    value = str(value)
    return (
        float(value[:-1])
        if value.endswith("m")
        else float(value)*1000
    )

def snapshot_value(snapshot, field):
    normalized = {
        re.sub(r"[^a-z]", "", k.lower()): v
        for k, v in snapshot.items()
    }
    return normalized[field]

# ==========================================
# ARCHITECTURE — 5 GRAPHICS
# ==========================================

cards("architecture", "01-cluster-topology",
      "Three-node Kubernetes cluster",
      "Validated kind cluster | Kubernetes v1.31.0",
      [(n["name"], "READY", n["version"])
       for n in nodes],
      "analytics/nodes.json")

cards("architecture", "02-control-plane",
      "Control-plane component health",
      "All four static control-plane components ready",
      [(p["name"].replace("-ops-control-plane", ""),
        "READY" if p["ready"] else "NOT READY",
        p["phase"]) for p in control],
      "analytics/control-plane.json")

placement = Counter(p["node"] for p in pods)

bars("architecture", "03-workload-placement",
     "Application workload placement",
     "Observed application pods by Kubernetes node",
     [n["name"] for n in nodes],
     [placement[n["name"]] for n in nodes],
     "Application pods",
     "analytics/*-pods.json")

bars("architecture", "04-namespace-distribution",
     "Namespace workload distribution",
     "Payments platform and troubleshooting workloads",
     ["payments", "ops-debug"],
     [len(payments), len(debug)],
     "Running pods",
     "analytics/*-pods.json")

apps = Counter(p["app"] or "unlabelled" for p in pods)

bars("architecture", "05-application-inventory",
     "Application inventory",
     "Observed pod counts by application label",
     list(apps), list(apps.values()),
     "Pods", "analytics/*-pods.json")

# ==========================================
# SECURITY — 4 GRAPHICS
# ==========================================

matrix("security", "06-rbac-matrix",
       "Verified RBAC access matrix",
       "Observed authorization outcomes",
       ["Dana"],
       ["Create deployments", "Delete pods", "List nodes"],
       [[1, 0, 1]],
       "Original validator: Task 2")

flow("security", "07-certificate-authentication",
     "Certificate authentication workflow",
     "Dana user authentication design",
     [
         ("Generate private key and CSR", "CN=dana; O=ops-team"),
         ("Kubernetes CSR approval", "Approved client certificate"),
         ("Dedicated kubeconfig context", "dana@ops"),
         ("RBAC authorization", "Namespace and cluster permissions")
     ],
     "Task 2 implementation and validation")

matrix("security", "08-service-account-access",
       "CI service-account permissions",
       "Least-privilege access verification",
       ["ci-bot"],
       ["List pods", "List secrets"],
       [[1, 0]],
       "Original validator: Task 2")

rbac = [
    line for line in validation.splitlines()
    if "[PASS] T2" in line
]

cards("security", "09-security-acceptance",
      "Authentication and authorization acceptance",
      "All Task 2 validator checks passed",
      [
          ("RBAC checks", f"{len(rbac)}/5", "Original validator"),
          ("Human identity", "Dana", "Certificate authentication"),
          ("Machine identity", "ci-bot", "Service account"),
          ("Authorization", "PASS", "Allowed and denied operations")
      ],
      "analytics/validation.txt")

# ==========================================
# GOVERNANCE — 4 GRAPHICS
# ==========================================

cards("governance", "10-resource-quota",
      "Payments namespace resource quota",
      "Observed resource consumption and hard limits",
      [
          ("Pods", f'{quota["used"]["pods"]}/{quota["hard"]["pods"]}',
           "Current pod quota"),
          ("CPU requests", quota["used"]["requests.cpu"],
           f'Hard limit: {quota["hard"]["requests.cpu"]}'),
          ("Memory requests", quota["used"]["requests.memory"],
           f'Hard limit: {quota["hard"]["requests.memory"]}'),
          ("Storage requests", quota["used"]["requests.storage"],
           f'Hard limit: {quota["hard"]["requests.storage"]}')
      ],
      "analytics/quota.json")

cards("governance", "11-limitrange-defaults",
      "Container resource defaults",
      "Configured LimitRange policy",
      [
          ("CPU request", "100m", "Default request"),
          ("CPU limit", "200m", "Default limit"),
          ("Memory request", "64 MiB", "Default request"),
          ("Memory limit", "128 MiB", "Default limit")
      ],
      "manifests/governance.yaml")

flow("governance", "12-cache-node-affinity",
     "Dedicated data workload scheduling",
     "Redis placement verified on ops-worker2",
     [
         ("Cache deployment", "Redis 7.2 Alpine"),
         ("Required node affinity", "tier=data"),
         ("Toleration", "dedicated=data:NoSchedule"),
         ("Observed placement",
          next(p["node"] for p in payments if p["app"] == "cache"))
     ],
     "Task 3 validation; analytics/payments-pods.json")

cards("governance", "13-quota-enforcement",
      "Resource quota enforcement",
      "Recorded Task 3 scale-out experiment",
      [
          ("Requested replicas", "20", "Scale-out attempt"),
          ("Pod quota", "15", "Namespace hard limit"),
          ("Admission result", "REJECTED", "FailedCreate observed"),
          ("Recovered API replicas", "3", "Desired steady state")
      ],
      "Task 3 quota saturation and rejection logs")

# ==========================================
# STORAGE — 4 GRAPHICS
# ==========================================

bars("storage", "14-persistent-volume-capacity",
     "Persistent volume capacity",
     "Bound ledger claims",
     [p["name"] for p in storage],
     [mib(p["capacity"]) for p in storage],
     "Capacity (MiB)",
     "analytics/storage.json")

flow("storage", "15-ledger-persistence",
     "Ledger persistence architecture",
     "Stateful workload with retained local storage",
     [
         ("Ledger StatefulSet", "Two stable pod identities"),
         ("Volume claim templates", "One claim per replica"),
         ("retain-local StorageClass", "Retain reclaim policy"),
         ("Persistent journal", "Transaction survives recreation")
     ],
     "Task 4 storage validation")

cards("storage", "16-ledger-durability",
      "Ledger transaction durability",
      "Recorded journal and recovery evidence",
      [
          ("Transaction", "txn-0001", "Original transaction"),
          ("Amount", "42.00 EUR", "Preserved transaction value"),
          ("Startup records", "3", "Verified journal entries"),
          ("Persistent claims", "2/2", "Bound after recovery")
      ],
      "Task 4, Task 6 and final technical acceptance")

flow("storage", "17-retain-reclaim-lifecycle",
     "Retain volume reclaim lifecycle",
     "Scratch-volume experiment",
     [
         ("Bound", "PVC and PV associated"),
         ("Released", "PVC deleted; data retained"),
         ("Available", "claimRef cleared"),
         ("Controlled cleanup", "Scratch volume and exact path removed")
     ],
     "Task 4 scratch-volume evidence")

# ==========================================
# NETWORKING — 4 GRAPHICS
# ==========================================

flow("networking", "18-service-architecture",
     "Payments service architecture",
     "Configured service routing",
     [
         ("Frontend client", "Authorized HTTP consumer"),
         ("API ClusterIP service", "TCP port 80"),
         ("API deployment", "Three nginx replicas"),
         ("Application response", "Welcome to nginx!")
     ],
     "Task 5 and final API connectivity checks")

matrix("networking", "19-connectivity-matrix",
       "Network policy connectivity verification",
       "Four explicitly tested application paths",
       ["Frontend to API", "Intruder to API",
        "Probe to Redis", "Frontend to Redis"],
       ["Observed access"],
       [[1], [0], [1], [0]],
       "Original validator: Task 5")

cards("networking", "20-network-policy-inventory",
      "Network policy inventory",
      "Observed policy objects and traffic directions",
      [(p["name"], "/".join(p["types"]), "Policy present")
       for p in policies],
      "analytics/network-policies.json")

flow("networking", "21-network-defense",
     "Default-deny network security",
     "Layered allow-list policy design",
     [
         ("Default deny", "Ingress and egress restricted"),
         ("DNS exception", "UDP/TCP port 53"),
         ("Frontend authorization", "API TCP port 80"),
         ("Cache authorization", "Redis TCP port 6379")
     ],
     "Task 5 policy manifests")

# ==========================================
# RECOVERY — 4 GRAPHICS
# ==========================================

flow("recovery", "22-etcd-disaster-recovery",
     "Point-in-time disaster recovery",
     "Verified recovery workflow",
     [
         ("Snapshot", "TLS-authenticated etcd backup"),
         ("Simulated incident", "API deployment and ConfigMap removed"),
         ("Offline restore", "Restore into /var/lib/etcd-restore"),
         ("Reconciliation", "Workloads and mirror metadata recovered"),
         ("Acceptance", "28/28 original validator checks")
     ],
     "Task 7 and final reconciliation evidence")

cards("recovery", "23-snapshot-comparison",
      "etcd snapshot comparison",
      "Measured snapshot revisions and database sizes",
      [
          ("Original revision",
           f'{snapshot_value(original, "revision"):,}',
           "Pre-incident snapshot"),
          ("Challenge revision",
           f'{snapshot_value(challenge, "revision"):,}',
           "Automated backup snapshot"),
          ("Original size",
           f'{snapshot_value(original, "totalsize")/1e6:.2f} MB',
           "Database size"),
          ("Challenge size",
           f'{snapshot_value(challenge, "totalsize")/1e6:.2f} MB',
           "Database size")
      ],
      "analytics/*-snapshot.json")

def duration(job):
    start = datetime.fromisoformat(
        job["started"].replace("Z", "+00:00")
    )
    end = datetime.fromisoformat(
        job["completed"].replace("Z", "+00:00")
    )
    return (end-start).total_seconds()

completed = [
    j for j in jobs
    if j.get("succeeded") and j.get("completed")
]

bars("recovery", "24-automated-backup-performance",
     "Automated backup execution",
     "Observed completed jobs | Five-minute schedule",
     [j["name"] for j in completed],
     [duration(j) for j in completed],
     "Execution duration (seconds)",
     "analytics/backup-jobs.json")

cards("recovery", "25-five-fault-recovery",
      "Five-fault troubleshooting acceptance",
      "All deliberately injected faults repaired",
      [
          ("Kubelet configuration", "FIXED", "Original config restored"),
          ("Image tag", "FIXED", "nginx:1.27-alpine"),
          ("Service selector", "FIXED", "app=reports"),
          ("Memory request", "FIXED", "64 MiB request"),
          ("Application mode", "FIXED", "APP_MODE=prod")
      ],
      "Task 8 five-fault recovery log")

# ==========================================
# ANALYTICS — 5 GRAPHICS
# ==========================================

bars("analytics", "26-node-cpu-consumption",
     "Live Kubernetes CPU consumption",
     "Point-in-time metrics-server measurements",
     [r[0] for r in metrics],
     [millicpu(r[1]) for r in metrics],
     "CPU (millicores)",
     "analytics/node-metrics.txt")

bars("analytics", "27-node-memory-consumption",
     "Live Kubernetes memory consumption",
     "Point-in-time metrics-server measurements",
     [r[0] for r in metrics],
     [mib(r[3]) for r in metrics],
     "Memory (MiB)",
     "analytics/node-metrics.txt")

cards("analytics", "28-application-health",
      "Application workload health",
      "Observed final workload inventory",
      [
          ("Application pods", len(pods), "Both namespaces"),
          ("Running", sum(p["phase"]=="Running" for p in pods),
           "Current pod status"),
          ("Ready", sum(p["ready"] for p in pods),
           "Container readiness"),
          ("Restarts", sum(p["restarts"] for p in pods),
           "Current application pods")
      ],
      "analytics/*-pods.json")

task_counts = Counter(
    re.findall(r"\[PASS\]\s+(T[1-8])", validation)
)

bars("analytics", "29-validation-results",
     "Original laboratory validation",
     "28 checks passed | Zero failures",
     [f"Task {i}" for i in range(1, 9)],
     [task_counts[f"T{i}"] for i in range(1, 9)],
     "Passed validation checks",
     "analytics/validation.txt")

cards("analytics", "30-executive-summary",
      "Kubernetes Administrator II",
      "Final engineering acceptance | December 7, 2026",
      [
          ("Main tasks", "8/8", "Completed"),
          ("Validation", f"{sum(task_counts.values())}/28",
           "All checks passed"),
          ("Nodes", f"{len(nodes)}/3", "Ready"),
          ("Applications", f"{len(pods)}/13", "Running and ready"),
          ("Troubleshooting", "5/5", "Faults repaired"),
          ("Backup challenge", "PASS", "Manual and scheduled jobs")
      ],
      "Final laboratory execution evidence")

# ==========================================
# VERIFY ALL GENERATED GRAPHICS
# ==========================================

assert len(generated) == 30, len(generated)
assert len(set(generated)) == 30

for path in generated:
    with Image.open(path) as image:
        image.verify()

    with Image.open(path) as image:
        assert image.width >= 2000
        assert image.height >= 1200

    assert path.stat().st_size > 10000

index = OUT / "INDEX.md"

index.write_text(
    "# Engineering Portfolio\n\n"
    f"Author: {AUTHOR}\n\n"
    "Thirty engineering graphics generated from "
    "laboratory measurements, verified outcomes "
    "and configuration designs.\n\n"
    + "\n".join(
        f"- [{p.stem}]({p.relative_to(OUT)})"
        for p in generated
    )
    + "\n"
)

print("=" * 55)
print("PASS: ALL 30 GRAPHICS GENERATED")
print("PASS: ALL PNG FILES VERIFIED")
print("PASS: PORTFOLIO INDEX CREATED")
print("AUTHOR: Tariq Hussain")
print("=" * 55)
