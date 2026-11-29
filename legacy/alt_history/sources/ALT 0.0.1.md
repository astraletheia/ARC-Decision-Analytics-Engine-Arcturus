
```dataviewjs
const CONDITIONS = [
    ["linear", "시스템의 선형성", "물리적 조건"],
    ["stationary", "시스템의 시불변성", "물리적 조건"],
    ["boundary", "경계조건 유지", "물리적 조건"],

    ["geometry", "설비 형상 및 치수 확보", "구조 모델"],
    ["mass", "질량 및 재료 물성 확보", "구조 모델"],
    ["stiffness", "강성 모델 확보 가능", "구조 모델"],

    ["force", "가진력 측정 가능", "가진 조건"],
    ["excitation", "충분한 모드 가진", "가진 조건"],
    ["broadband", "OMA에 적합한 가진 특성", "가진 조건"],

    ["response", "시간영역 진동 응답 확보", "측정 조건"],
    ["position", "센서 위치 및 방향 확인", "측정 조건"],
    ["spatial", "충분한 공간적 관측 자유도", "측정 조건"],
    ["sampling", "충분한 샘플링 주파수", "측정 조건"],
    ["duration", "충분한 연속 측정시간", "측정 조건"]
];

const METHODS = {
    FEM: {
        name: "이론적 모드해석",
        req: [
            "linear", "stationary", "boundary",
            "geometry", "mass", "stiffness"
        ]
    },

    EMA: {
        name: "실험적 모드해석",
        req: [
            "linear", "stationary", "boundary",
            "force", "excitation", "response",
            "position", "spatial", "sampling",
            "duration"
        ]
    },

    OMA: {
        name: "운전 중 모드해석",
        req: [
            "linear", "stationary", "boundary",
            "excitation", "broadband", "response",
            "position", "spatial", "sampling",
            "duration"
        ]
    }
};

// 임시 상태 — Properties에 저장하지 않음
const state = {};
const selectors = {};

CONDITIONS.forEach(([key]) => {
    state[key] = "unknown";
});

const root = dv.container.createDiv();

const style = document.createElement("style");

style.textContent = `
.modal-grid {
    display: grid;
    grid-template-columns: repeat(
        auto-fit, minmax(140px, 1fr)
    );
    gap: 10px;
    margin: 15px 0;
}

.modal-card {
    border: 1px solid var(--background-modifier-border);
    background: var(--background-secondary);
    border-radius: 8px;
    padding: 14px;
}

.modal-score {
    font-size: 28px;
    font-weight: bold;
    margin: 8px 0;
}

.modal-track {
    height: 7px;
    border-radius: 4px;
    background: var(--background-modifier-border);
    overflow: hidden;
    margin: 10px 0;
}

.modal-bar {
    height: 100%;
    background: #6487ad;
    transition: width 0.2s;
}

.modal-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    padding: 8px 0;
    border-bottom: 1px solid
        var(--background-modifier-border);
}

.modal-result {
    padding: 12px;
    margin: 8px 0;
    border-left: 3px solid #888;
    background: var(--background-secondary);
}

.modal-reset {
    width: 100%;
    margin: 16px 0;
    padding: 8px;
    cursor: pointer;
}
`;

root.appendChild(style);

const dashboard = root.createDiv({
    cls: "modal-grid"
});

const controls = root.createDiv();

root.createEl("h3", {
    text: "최종 적용 가능성 판정"
});

const results = root.createDiv();

// 분석 가능성 판정
function evaluate(req) {

    const passed = req.filter(
        k => state[k] === "yes"
    );

    const failed = req.filter(
        k => state[k] === "no"
    );

    const unknown = req.filter(
        k => state[k] === "unknown"
    );

    let status;
    let color;

    if (failed.length > 0) {
        status = "조건 미충족";
        color = "#d65c5c";

    } else if (unknown.length > 0) {
        status = "추가 확인 필요";
        color = "#c49b50";

    } else {
        status = "기본 조건 충족";
        color = "#519872";
    }

    return {
        passed,
        failed,
        unknown,
        status,
        color,
        ratio: passed.length / req.length
    };
}

function getName(key) {
    return CONDITIONS.find(
        c => c[0] === key
    )?.[1] || key;
}

// 대시보드 렌더링
function render() {

    dashboard.replaceChildren();
    results.replaceChildren();

    for (const [key, method] of Object.entries(METHODS)) {

        const r = evaluate(method.req);

        const card = dashboard.createDiv({
            cls: "modal-card"
        });

        card.createEl("strong", {
            text: key
        });

        card.createDiv({
            text: method.name
        });

        card.createDiv({
            cls: "modal-score",
            text: `${Math.round(r.ratio * 100)}%`
        });

        const track = card.createDiv({
            cls: "modal-track"
        });

        const bar = track.createDiv({
            cls: "modal-bar"
        });

        bar.style.width = `${r.ratio * 100}%`;

        const status = card.createDiv({
            text: r.status
        });

        status.style.color = r.color;

        card.createDiv({
            text: `${r.passed.length} / ${method.req.length}`
        });

        const result = results.createDiv({
            cls: "modal-result"
        });

        result.style.borderLeftColor = r.color;

        result.createEl("strong", {
            text: `${key} — ${r.status}`
        });

        if (r.failed.length) {
            result.createEl("p", {
                text: "미충족: " +
                    r.failed.map(getName).join(", ")
            });
        }

        if (r.unknown.length) {
            result.createEl("p", {
                text: "미확인: " +
                    r.unknown.map(getName).join(", ")
            });
        }

        if (!r.failed.length && !r.unknown.length) {
            result.createEl("p", {
                text: "기본 조건 충족. 상세 타당성 검토 가능."
            });
        }
    }
}

// 조건 선택 인터페이스
let previousGroup = "";

CONDITIONS.forEach(([key, label, group]) => {

    if (group !== previousGroup) {

        controls.createEl("h4", {
            text: group
        });

        previousGroup = group;
    }

    const row = controls.createDiv({
        cls: "modal-row"
    });

    row.createSpan({
        text: label
    });

    const select = row.createEl("select");

    [
        ["unknown", "미확인"],
        ["yes", "충족"],
        ["no", "미충족"]
    ].forEach(([value, text]) => {

        select.createEl("option", {
            value,
            text
        });
    });

    select.value = state[key];

    selectors[key] = select;

    select.addEventListener("change", () => {

        state[key] = select.value;

        render();
    });
});

// 초기화 버튼
const resetButton = root.createEl("button", {
    cls: "modal-reset",
    text: "전체 조건 초기화"
});

resetButton.addEventListener("click", () => {

    CONDITIONS.forEach(([key]) => {

        state[key] = "unknown";

        selectors[key].value = "unknown";
    });

    render();
});

render();
```
```