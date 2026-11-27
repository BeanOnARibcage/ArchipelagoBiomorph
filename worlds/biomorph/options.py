from Options import PerGameCommonOptions, Choice
from dataclasses import dataclass

class ReduceShopPrices(Choice):
	"""Whether to reduce some or all shop
	prices to 20% of their normal value.
	Choosing early will only reduce the
	prices of shop items that you could
	gain access to before getting out of
	Blightmoor."""
	
	option_none = 0
	option_early = 1
	option_all = 2
	
	default = option_early
	display_name = "Reduce Shop Prices"
	
class PokingTheMonsterRequirements(Choice):
	"""Which of the items required to get out
	of Blightmoor should be randomized.
	All: the wrench, the SAFE kit, and all
	the tracking center blueprints will be
	placed randomly.
	Wrench Only: the SAFE kit and the first
	tracking center blueprint will be placed
	in their original locations.
	None: the wrench, the SAFE kit, and the
	first tracking center blueprint will all
	be placed in their original locations."""
	
	option_all = 0
	option_wrench_only = 1
	option_none = 2
	
	default = option_wrench_only
	display_name = "Poking the Monster Requirements"

class StartingWeapon(Choice):
	"""Choose any to have a completely random
	starting weapon, choose chargeless to have
	a random starting weapon limited to only
	the ones that can't run out of charges, 
	or choose a specific starting weapon.
	Use weights for a custom weapon pool."""

	option_any = 0
	option_chargeless = 1
	
	option_the_bruisers = 2
	option_phoenix_blow = 3
	
	option_the_executioner = 5
	option_pain_legion = 6
	option_shadow_sting = 7
	option_ferrox_specter = 8
	option_calamity_bringer = 9
	
	option_fubirang_biomorph = 15
	option_scarbyttle_biomorph = 16
	option_toroth_biomorph = 17
	option_sorios_biomorph = 18
	option_klerek_biomorph = 19
	option_skrasos_biomorph = 20
	option_spyrux_biomorph = 21
	option_roltys_biomorph = 22
	
	default = option_any
	display_name = "Starting Weapon"
	

@dataclass
class BiomorphOptions(PerGameCommonOptions):
	starting_weapon: StartingWeapon
	reduce_shop_prices: ReduceShopPrices
	poking_the_monster_requirements: PokingTheMonsterRequirements