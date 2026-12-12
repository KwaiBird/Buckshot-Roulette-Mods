extends Node

const Selector := preload("slot_selector.gd")
const MAIN_SCENE := "res://scenes/main.tscn"
const ITEM_MANAGER := "res://scripts/ItemManager.gd"
const MAIN_BUTTON := "res://scripts/ButtonClass_Main.gd"


func _init() -> void:
	ModLoaderMod.add_hook(_on_intake_focus, ITEM_MANAGER, "SetIntakeFocus")
	ModLoaderMod.add_hook(_on_button_pressed, MAIN_BUTTON, "OnPress")


func _on_intake_focus(chain: ModLoaderHookChain, intake: bool) -> void:
	chain.execute_next([intake])
	var manager: Node = chain.reference_object
	if intake or not _is_single_player(manager) or not manager.cursor.controller_active:
		return
	if manager.btn_grids.size() != Selector.SLOT_COUNT:
		return
	var item: Node = manager.activeItem
	if not is_instance_valid(item) or item.is_queued_for_deletion() or item.get_child_count() < 2:
		return

	var item_branch: Node = item.get_child(1)
	var positions: Array[Vector3] = []
	for grid in manager.gridParentArray:
		positions.append(grid.position)
	var matching: Array[int] = []
	for branch in manager.items_dynamicInteractionArray:
		if not is_instance_valid(branch) or branch == item_branch or not branch.isPlayerSide:
			continue
		if branch.get_parent().is_queued_for_deletion() or branch.itemName != item_branch.itemName:
			continue
		var slot: int = branch.itemGridIndex
		if slot >= 0 and slot < manager.gridOccupiedArray.size() and manager.gridOccupiedArray[slot]:
			matching.append(slot)

	var slot := Selector.choose(manager.gridOccupiedArray, positions, matching)
	if slot >= 0:
		var button: Control = manager.btn_grids[slot]
		if button.is_visible_in_tree():
			button.grab_focus()


func _on_button_pressed(chain: ModLoaderHookChain) -> void:
	var handler: Node = chain.reference_object
	var interaction: Node = handler.interaction
	if not _is_single_player(interaction) or not handler.overridingMouseRaycast:
		chain.execute_next()
		return
	var manager: Node = interaction.itemManager
	var button: Control = handler.get_parent()
	var slot: int = manager.btn_grids.find(button)
	if slot < 0 or slot >= manager.gridParentArray.size() or not button.is_visible_in_tree():
		chain.execute_next()
		return
	if not manager.cursor.controller_active or not button.has_focus():
		chain.execute_next()
		return

	# The standard button handler reads the interaction manager's cached target.
	# Use this button's grid for that synchronous call and its permission check.
	var branch: Node = manager.gridParentArray[slot].get_child(0)
	if not branch.isGrid or branch.gridIndex != slot:
		push_error("ItemPlacement: unexpected grid index for slot %d" % slot)
		return
	var previous: Variant = interaction.activeInteractionBranch
	interaction.activeInteractionBranch = branch
	chain.execute_next()
	if is_instance_valid(interaction) and interaction.activeInteractionBranch == branch:
		interaction.activeInteractionBranch = previous if is_instance_valid(previous) else null


func _is_single_player(node: Node) -> bool:
	if not is_instance_valid(node) or not node.is_inside_tree():
		return false
	var scene := node.get_tree().current_scene
	return is_instance_valid(scene) and scene.scene_file_path == MAIN_SCENE
