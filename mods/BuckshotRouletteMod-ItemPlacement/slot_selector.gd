extends RefCounted

# Build 16736575. Back: 0 1 | 4 5. Front: 2 3 | 6 7.
const SLOT_COUNT := 8
const INNER_SLOTS := [1, 3, 4, 6]
const FRONT_SLOTS := [2, 3, 6, 7]
const ROW_NEIGHBOR := [1, 0, 3, 2, 5, 4, 7, 6]


static func choose(occupied: Array[bool], positions: Array[Vector3], matching: Array[int]) -> int:
	if occupied.size() != SLOT_COUNT or positions.size() != SLOT_COUNT:
		return -1
	# Prefer the empty neighbor in the same row, choosing the back row first.
	for slot in [0, 1, 4, 5, 2, 3, 6, 7]:
		if not occupied[slot] and occupied[ROW_NEIGHBOR[slot]] and matching.has(ROW_NEIGHBOR[slot]):
			return slot
	# A free pair lets the next item of this type sit beside it. Check both rows before falling back.
	if matching.is_empty():
		for slot in [1, 4, 3, 6]:
			if not occupied[slot] and not occupied[ROW_NEIGHBOR[slot]]:
				return slot

	var matching_inner: Array[int] = []
	for slot in matching:
		if INNER_SLOTS.has(slot):
			matching_inner.append(slot)

	var best_slot := -1
	var best_rank := SLOT_COUNT
	var best_distance := INF
	var best_depth := 2
	for slot in range(SLOT_COUNT):
		if occupied[slot]:
			continue
		var rank := _rank(slot, matching_inner)
		var distance := INF
		var distance_targets := matching
		if not matching_inner.is_empty() and rank == 0:
			distance_targets = matching_inner
		for other in distance_targets:
			distance = minf(distance, positions[slot].distance_squared_to(positions[other]))
		var depth := 1 if FRONT_SLOTS.has(slot) else 0
		if rank < best_rank or (rank == best_rank and (distance < best_distance or (distance == best_distance and depth < best_depth))):
			best_slot = slot
			best_rank = rank
			best_distance = distance
			best_depth = depth
	return best_slot


static func _rank(slot: int, matching_inner: Array[int]) -> int:
	var depth := 1 if FRONT_SLOTS.has(slot) else 0
	var inner := INNER_SLOTS.has(slot)
	if matching_inner.is_empty():
		return depth if inner else depth + 2
	if inner:
		return depth + 4
	for other in matching_inner:
		if (other < 4) == (slot < 4):
			return 0
	return depth + 2
