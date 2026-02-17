# Jay First Nodes for ComfyUI

ComfyUI용 커스텀 노드 모음입니다. 영상 제작 및 이미지 처리를 위한 전문 도구들을 제공합니다.

![Jay Film Grain Node](screenshot.png)

## 📦 설치 방법

### 방법 1: Git Clone (권장)
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/dit-jay93/jay_first_nodes.git
```

### 방법 2: 수동 설치
1. 이 저장소를 다운로드합니다
2. `ComfyUI/custom_nodes/jay_first_nodes` 폴더에 압축을 풉니다
3. ComfyUI를 재시작합니다

## 🎬 노드 목록

### Jay Film Grain
영화 필름 그레인 효과를 이미지에 추가하는 노드입니다. 실제 필름 스캔과 유사한 자연스러운 그레인을 생성합니다.

**카테고리**: `Jay/Plate`

**입력 파라미터**:
- **image** (IMAGE): 그레인을 추가할 입력 이미지
- **strength** (FLOAT): 그레인 강도 (기본값: 0.08, 범위: 0.0 ~ 1.0)
  - 전체적인 그레인의 세기를 조절합니다
- **grain_size** (FLOAT): 그레인 크기 (기본값: 1.5, 범위: 0.5 ~ 8.0)
  - 1.0 = 픽셀 단위 그레인
  - 값이 클수록 더 거친 그레인이 생성됩니다
- **luma_weight** (FLOAT): 휘도 가중치 (기본값: 0.6, 범위: 0.0 ~ 1.0)
  - 0.0 = 균일한 그레인
  - 1.0 = 어두운 영역과 중간톤에 그레인이 더 강하게 적용 (필름 특성)
- **monochrome** (BOOLEAN): 흑백 그레인 여부 (기본값: True)
  - True: 전형적인 필름 스캔과 같은 흑백 그레인
  - False: 미묘한 컬러 그레인
- **seed** (INT): 시드값 (기본값: 1234, 범위: 0 ~ 2,147,483,647)
  - 동일한 시드값으로 렌더 간 일관된 그레인 패턴 생성

**출력**:
- **IMAGE**: 그레인이 적용된 이미지

**기술적 특징**:
- Rec.709 휘도 계산을 사용한 루마 기반 그레인 가중치
- 시드 기반 결정론적 노이즈 생성으로 재현 가능한 결과
- 바이리니어 업샘플링을 통한 자연스러운 그레인 크기 조절
- 0.0 ~ 1.0 범위의 ComfyUI IMAGE 텐서 형식 준수

## 💡 사용 예시

### 기본 사용
1. ComfyUI 워크플로우에서 이미지를 로드합니다
2. `Jay Film Grain` 노드를 추가합니다
3. 이미지 출력을 노드에 연결합니다
4. 원하는 파라미터를 조정합니다:
   - **영화적 느낌**: strength=0.05~0.1, grain_size=1.5~2.0, luma_weight=0.6
   - **강한 빈티지 효과**: strength=0.15~0.25, grain_size=2.5~4.0, luma_weight=0.8
   - **미묘한 질감**: strength=0.02~0.04, grain_size=1.0~1.5, luma_weight=0.3

### 추천 설정

**영화 필름 룩**:
```
strength: 0.08
grain_size: 1.5
luma_weight: 0.6
monochrome: True
```

**빈티지 사진**:
```
strength: 0.15
grain_size: 2.5
luma_weight: 0.8
monochrome: True
```

**디지털 노이즈 감소 보정**:
```
strength: 0.03
grain_size: 1.0
luma_weight: 0.3
monochrome: True
```

## 🔧 요구사항

- ComfyUI
- PyTorch

## 📝 라이센스

MIT License

## 🤝 기여

이슈 및 풀 리퀘스트를 환영합니다!

## 📧 연락처

문의사항이나 제안사항이 있으시면 GitHub Issues를 통해 알려주세요.

---

Made with ❤️ for ComfyUI community
