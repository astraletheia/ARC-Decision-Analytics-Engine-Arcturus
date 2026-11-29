```dataviewjs
// ========================================
// 1. 전제 조건 및 판단 기준
// ========================================

const GROUPS = [
    {
        name: "물리적 조건",
        items: [
            [
                "linear",
                "시스템의 선형성",
                "가진력 2배 증가 시 응답도 약 2배 증가. 중첩 원리가 성립하는 범위에서 분석."
            ],
            [
                "stationary",
                "시스템의 시불변성",
                "측정 중 질량, 강성, 감쇠 특성이 일정하게 유지되어야 함."
            ],
            [
                "boundary",
                "경계조건 유지",
                "측정 중 설비의 체결, 고정, 지지 조건이 변하지 않아야 함."
            ]
        ]
    },
    {
        name: "구조 모델",
        items: [
            [
                "geometry",
                "설비 형상 및 치수 확보",
                "예: CAD, 3D 모델, 구조 도면, 주요 부품 치수."
            ],
            [
                "mass",
                "질량 및 재료 물성 확보",
                "예: 질량, 밀도, 탄성계수, 포아송비."
            ],
            [
                "stiffness",
                "강성 모델 확보 가능",
                "재료 물성, 형상, 연결 및 경계조건을 통해 강성 행렬을 구성할 수 있어야 함."
            ]
        ]
    },
    {
        name: "가진 조건",
        items: [
            [
                "force",
                "가진력 측정 가능",
                "예: 임팩트 해머, 가진기, Force Sensor. 가진력의 크기와 시간정보 확보."
            ],
            [
                "excitation",
                "충분한 모드 가진",
                "목표 모드가 실제로 활성화되고 해당 응답이 측정 노이즈와 구분되어야 함."
            ],
            [
                "broadband",
                "OMA에 적합한 가진 특성",
                "관심 주파수 대역에 충분한 가진 성분 존재. 주기적 가진과 구조 모드 구분 필요."
            ]
        ]
    },
    {
        name: "측정 조건",
        items: [
            [
                "response",
                "시간영역 진동 응답 확보",
                "예: 시간에 따른 변위, 속도, 가속도 파형. 단순 RMS 기록만으로는 제한적."
            ],
            [
                "position",
                "센서 위치 및 방향 확인",
                "센서의 설치 좌표 및 X/Y/Z 측정 방향 확보."
            ],
            [
                "spatial",
                "충분한 공간적 관측 자유도",
                "목표 모드들을 구분하고 상대적인 모드 형상을 식별할 수 있는 측정점 확보."
            ],
            [
                "sampling",
                "충분한 샘플링 주파수",
                "이론적 최소: fs > 2 × fmax. 실무 초기 권장: fs = 5~10 × fmax."
            ],
            [
                "duration",
                "충분한 연속 측정시간",
                "주파수 격자 간격 Δf = 1/T. 예: 0.1 Hz 격자 간격에 최소 10초. 실제 모드 분리에는 더 긴 측정이 필요할 수 있음."
            ]
        ]
    }
];

const CONDITIONS = GROUPS.flatMap(
    group => group.items
);

// ========================================
// 2. 분석 방법별 필수 조건
// ========================================

const METHODS = {
    FEM: {
        name: "이론적 모드해석",
        req: [
            "linear",
            "stationary",
            "boundary",
            "geometry",
            "mass",
            "stiffness"
        ]
    },

    EMA: {
        name: "실험적 모드해석",
        req: [
            "linear",
            "stationary",
            "boundary",
            "force",
            "excitation",
            "response",
            "position",
            "spatial",
            "sampling",
            "duration"
        ]
    },

    OMA: {
        name: "운전 중 모드해석",
        req: [
            "linear",
            "stationary",
            "boundary",
            "excitation",
            "broadband",
            "response",
            "position",
            "spatial",
            "sampling",
            "duration"
        ]
    }
};

// ========================================
// 3. 임시 상태 관리
// Properties 사용하지 않음
// ========================================

const state = {};
const selectors = {};

CONDITIONS.forEach(([key]) => {
    state[key] = "unknown";
});

const root = dv.container.createDiv({
    cls: "modal-checker"
});

// ========================================
// 4. 디자인
// ========================================

const style = document.createElement("style");

style.textContent = `
.modal-checker .modal-grid {
    display: grid;
    grid-template-columns: repeat(
        auto-fit, minmax(130px, 1fr)
    );
    gap: 10px;
    margin: 12px 0 20px;
}

.modal-checker .modal-card {
    border: 1px solid var(--background-modifier-border);
    background: var(--background-secondary);
    border-radius: 8px;
    padding: 14px;
}

.modal-checker .modal-section {
    border: 1px solid var(--background-modifier-border);
    border-radius: 10px;
    padding: 18px;
    margin: 16px 0;
    background: var(--background-primary);
}

.modal-checker .modal-section-title {
    font-size: 17px;
    font-weight: 700;
    padding-bottom: 12px;
    margin-bottom: 8px;
    border-bottom: 1px solid
        var(--background-modifier-border);
}

.modal-checker .modal-score {
    font-size: 28px;
    font-weight: bold;
    margin: 8px 0;
}

.modal-checker .modal-track {
    height: 7px;
    border-radius: 4px;
    background: var(--background-modifier-border);
    overflow: hidden;
    margin: 10px 0;
}

.modal-checker .modal-bar {
    height: 100%;
    background: #6487ad;
    transition: width 0.2s;
}

.modal-checker .modal-row {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
    padding: 12px 0;
    border-bottom: 1px solid
        var(--background-modifier-border);
}

.modal-checker .modal-info {
    flex: 1;
    min-width: 0;
}

.modal-checker .modal-label {
    font-weight: 600;
    margin-bottom: 5px;
}

.modal-checker .modal-criteria {
    font-size: 0.85em;
    line-height: 1.6;
    color: var(--text-muted);
}

.modal-checker select {
    min-width: 85px;
    flex-shrink: 0;
}

.modal-checker .modal-result {
    padding: 12px;
    margin: 10px 0;
    border-left: 3px solid #888;
    border-radius: 4px;
    background: var(--background-secondary);
}

.modal-checker .modal-result p {
    font-size: 0.9em;
    line-height: 1.6;
    margin: 8px 0;
}

.modal-checker .modal-calculator {
    border: 1px solid var(--background-modifier-border);
    border-radius: 8px;
    padding: 14px;
    margin: 15px 0;
    background: var(--background-secondary);
}

.modal-checker .modal-input-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin: 10px 0;
}

.modal-checker input {
    width: 110px;
}

.modal-checker .modal-reset {
    width: 100%;
    margin: 10px 0;
    padding: 8px;
    cursor: pointer;
}
`;

root.appendChild(style);

// ========================================
// 5. 상단 대시보드
// ========================================

const dashboard = root.createDiv({
    cls: "modal-grid"
});

// ========================================
// 6. 분석 가능성 판정
// ========================================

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

// ========================================
// 7. 영역별 박스 생성
// ========================================

function createSection(title) {

    const section = root.createDiv({
        cls: "modal-section"
    });

    section.createDiv({
        cls: "modal-section-title",
        text: title
    });

    return section;
}

// ========================================
// 8. 샘플링 주파수 계산기
// ========================================

function createSamplingCalculator(parent) {

    const calc = parent.createDiv({
        cls: "modal-calculator"
    });

    calc.createEl("strong", {
        text: "샘플링 주파수 적절성 계산기"
    });

    function createInput(label, value) {

        const row = calc.createDiv({
            cls: "modal-input-row"
        });

        row.createSpan({text: label});

        const input = row.createEl("input");

        input.type = "number";
        input.min = "0";
        input.step = "any";
        input.value = value;

        return input;
    }

    const fmaxInput = createInput(
        "목표 최대 주파수 (Hz)", 100
    );

    const fsInput = createInput(
        "실제 샘플링 주파수 (Hz)", 10
    );

    const output = calc.createDiv();

    function calculate() {

        output.replaceChildren();

        const fmax = Number(fmaxInput.value);
        const fs = Number(fsInput.value);

        if (
            !Number.isFinite(fmax) ||
            !Number.isFinite(fs) ||
            fmax <= 0 ||
            fs <= 0
        ) {
            output.createEl("p", {
                text: "양수의 주파수를 입력하세요."
            });
            return;
        }

        const ratio = fs / fmax;
        const nyquist = fs / 2;

        const fmt = n => n.toLocaleString(
            "ko-KR",
            {maximumFractionDigits: 3}
        );

        const rows = [
            `나이퀴스트 주파수: ${fmt(nyquist)} Hz`,
            `샘플링 배율: ${fmt(ratio)}배`,
            `이론적 최소: ${fmt(2*fmax)} Hz 초과`,
            `실무 초기 권장: ${fmt(5*fmax)} ~ ${fmt(10*fmax)} Hz`
        ];

        rows.forEach(text => {
            output.createEl("div", {text});
        });

        let status;
        let color;

        if (ratio <= 2) {
            status = "이론적 조건 미충족";
            color = "#d65c5c";

        } else if (ratio < 5) {
            status = "이론적 조건 충족 / 추가 검토 필요";
            color = "#c49b50";

        } else {
            status = "실무 초기 권장 배율 충족";
            color = "#519872";
        }

        const result = output.createEl("p", {
            text: "판정: " + status
        });

        result.style.color = color;
        result.style.fontWeight = "bold";

        output.createDiv({
            cls: "modal-criteria",
            text: "※ 센서 대역폭 및 Anti-aliasing Filter 별도 확인 필요. 계산 결과는 샘플링 조건 선택에 자동 반영하지 않음."
        });
    }

    fmaxInput.addEventListener(
        "input", calculate
    );

    fsInput.addEventListener(
        "input", calculate
    );

    calculate();
}

// ========================================
// 9. 조건 선택 인터페이스
// ========================================

GROUPS.forEach(group => {

    const section = createSection(group.name);

    group.items.forEach(
        ([key, label, criteria]) => {

        const row = section.createDiv({
            cls: "modal-row"
        });

        const info = row.createDiv({
            cls: "modal-info"
        });

        info.createDiv({
            cls: "modal-label",
            text: label
        });

        info.createDiv({
            cls: "modal-criteria",
            text: "판단 기준: " + criteria
        });

        const select = row.createEl("select");

        [
            ["unknown", "미확인"],
            ["yes", "충족"],
            ["no", "미충족"]
        ].forEach(([value, text]) => {

            const option = select.createEl(
                "option",
                {text}
            );

            option.value = value;
        });

        select.value = state[key];

        selectors[key] = select;

        select.addEventListener("change", () => {
            state[key] = select.value;
            render();
        });
    });

    if (group.name === "측정 조건") {
        createSamplingCalculator(section);
    }
});

// ========================================
// 10. 최종 판정 박스
// ========================================

const finalSection = createSection(
    "최종 적용 가능성 판정"
);

const results = finalSection.createDiv();

// ========================================
// 11. 대시보드 렌더링
// ========================================

function render() {

    dashboard.replaceChildren();
    results.replaceChildren();

    for (
        const [key, method]
        of Object.entries(METHODS)
    ) {

        const r = evaluate(method.req);

        const card = dashboard.createDiv({
            cls: "modal-card"
        });

        card.createEl("strong", {
            text: key
        });

        card.createDiv({
            cls: "modal-criteria",
            text: method.name
        });

        card.createDiv({
            cls: "modal-score",
            text: `${Math.round(r.ratio*100)}%`
        });

        const track = card.createDiv({
            cls: "modal-track"
        });

        const bar = track.createDiv({
            cls: "modal-bar"
        });

        bar.style.width = `${r.ratio*100}%`;

        const status = card.createDiv({
            text: r.status
        });

        status.style.color = r.color;

        card.createDiv({
            cls: "modal-criteria",
            text: `${r.passed.length} / ${method.req.length} 충족`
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

// ========================================
// 12. 초기화 버튼
// ========================================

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