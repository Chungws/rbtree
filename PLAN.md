# Red-Black Tree 구현 계획

## 개요
Python으로 Red-Black Tree를 단계별로 구현합니다.

---

## Phase 1: 기본 구조

### 목표
Node 클래스와 RBTree 클래스의 기본 뼈대를 만듭니다.

### 구현할 것

#### Node 클래스
- `key`: 노드가 저장하는 값
- `color`: "RED" 또는 "BLACK"
- `left`: 왼쪽 자식
- `right`: 오른쪽 자식
- `parent`: 부모 노드

#### RBTree 클래스
- `NIL`: sentinel 노드 (color는 BLACK, key는 None)
- `root`: 트리의 루트 (초기값은 NIL)

### 체크리스트
- [x] Node 클래스 정의
- [x] RBTree 클래스 정의
- [x] NIL 노드 생성 (BLACK)
- [x] root를 NIL로 초기화

---

## Phase 2: 회전 연산

### 목표
RB Tree의 핵심 연산인 좌회전, 우회전을 구현합니다.

### 구현할 것

#### left_rotate(self, x)
```
    x                y
   / \      →      / \
  a   y           x   c
     / \         / \
    b   c       a   b
```

#### right_rotate(self, y)
```
      y              x
     / \     →      / \
    x   c          a   y
   / \                / \
  a   b              b   c
```

### 주의사항
- 부모 포인터도 올바르게 업데이트해야 함
- root가 바뀌는 경우 처리

### 체크리스트
- [x] left_rotate 구현
- [x] right_rotate 구현

---

## Phase 3: 삽입

### 목표
새로운 키를 RB Tree에 삽입합니다.

### 구현할 것

#### insert(self, key)
1. BST 방식으로 올바른 위치 찾기
2. 새 노드 생성 (색상: RED)
3. 트리에 연결
4. insert_fixup 호출

#### insert_fixup(self, z)
RB Tree 속성을 복구합니다.

**Case 1**: 삼촌이 RED
- 부모와 삼촌을 BLACK으로
- 조부모를 RED로
- z를 조부모로 이동

**Case 2**: 삼촌이 BLACK, z가 안쪽 자식
- 회전으로 Case 3으로 변환

**Case 3**: 삼촌이 BLACK, z가 바깥쪽 자식
- 부모를 BLACK, 조부모를 RED
- 조부모 기준 회전

### 체크리스트
- [x] insert 구현
- [x] insert_fixup 구현

---

## Phase 4: 탐색 & 순회

### 목표
트리에서 값을 찾고 순회합니다.

### 구현할 것

#### search(self, key)
- key를 가진 노드를 반환
- 없으면 None 반환

#### inorder(self)
- 중위 순회 결과를 리스트로 반환
- 예: [1, 3, 5, 7, 9]

### 체크리스트
- [x] search 구현
- [x] inorder 구현

---

## Phase 5: 삭제 (심화)

### 목표
노드를 삭제하고 RB 속성을 유지합니다.

### 구현할 것

#### minimum(self, node)
- 서브트리에서 가장 작은 노드 반환

#### transplant(self, u, v)
- u를 v로 교체 (부모 링크 업데이트)

#### delete(self, key)
1. 삭제할 노드 찾기
2. BST 삭제 수행
3. 필요시 delete_fixup 호출

#### delete_fixup(self, x)
**Case 1**: 형제가 RED
**Case 2**: 형제가 BLACK, 형제의 자식 둘 다 BLACK
**Case 3**: 형제가 BLACK, 형제의 안쪽 자식만 RED
**Case 4**: 형제가 BLACK, 형제의 바깥쪽 자식이 RED

### 체크리스트
- [x] minimum 구현
- [x] transplant 구현
- [ ] delete 구현
- [ ] delete_fixup 구현

---

## RB Tree 속성 (참고)

1. 모든 노드는 RED 또는 BLACK
2. 루트는 BLACK
3. 모든 NIL(리프)는 BLACK
4. RED 노드의 자식은 모두 BLACK (연속 RED 불가)
5. 각 노드에서 리프까지 모든 경로의 BLACK 수 동일

---

## 진행 방법

1. `rbtree.py` 파일에 구현
2. 각 Phase 완료 시 알려주기
3. 테스트 실행 후 피드백
4. 통과하면 다음 Phase로
