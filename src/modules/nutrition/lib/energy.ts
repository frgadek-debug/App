/**
 * Calorie target rules ("Zdrowe granice" in the concept document):
 * - Mifflin–St Jeor BMR × activity multiplier
 * - weight change at most 0.5 kg per week
 * - hard minimum that can never be undercut
 * - under 18: no weight-loss targets (maintenance only)
 */
import type { ActivityLevel, Goal, Sex } from '@/shared/db/schema/enums';

export const ACTIVITY_MULTIPLIERS: Record<ActivityLevel, number> = {
  sedentary: 1.2,
  light: 1.375,
  moderate: 1.55,
  active: 1.725,
  very_active: 1.9,
};

/** Approximate energy in 1 kg of body weight. */
export const KCAL_PER_KG = 7700;
export const MAX_WEEKLY_CHANGE_KG = 0.5;
/** ≈ 550 kcal/day: the deficit or surplus that equals 0.5 kg per week. */
export const MAX_DAILY_ENERGY_DELTA = Math.round((MAX_WEEKLY_CHANGE_KG * KCAL_PER_KG) / 7);
/** Hard floor for the daily target. */
export const MIN_DAILY_KCAL: Record<Sex, number> = { female: 1200, male: 1500 };
export const ADULT_AGE = 18;
/** Gentle surplus for muscle gain (well under the 0.5 kg/week cap). */
export const MUSCLE_GAIN_SURPLUS = 250;
/** Deficit for fat loss as a share of TDEE, capped by MAX_DAILY_ENERGY_DELTA. */
export const FAT_LOSS_DEFICIT_SHARE = 0.2;

export interface BodyData {
  sex: Sex;
  ageYears: number;
  heightCm: number;
  weightKg: number;
}

export function basalMetabolicRate({ sex, ageYears, heightCm, weightKg }: BodyData): number {
  const base = 10 * weightKg + 6.25 * heightCm - 5 * ageYears;
  return sex === 'male' ? base + 5 : base - 161;
}

export function totalDailyEnergyExpenditure(body: BodyData, activity: ActivityLevel): number {
  return basalMetabolicRate(body) * ACTIVITY_MULTIPLIERS[activity];
}

const roundTo10 = (value: number) => Math.round(value / 10) * 10;

/** Daily calorie target for a goal, always within the healthy limits above. */
export function dailyCalorieTarget(body: BodyData, activity: ActivityLevel, goal: Goal): number {
  const tdee = totalDailyEnergyExpenditure(body, activity);
  const isAdult = body.ageYears >= ADULT_AGE;
  const floor = MIN_DAILY_KCAL[body.sex];

  let target = tdee;
  if (goal === 'fat_loss' && isAdult) {
    target = tdee - Math.min(tdee * FAT_LOSS_DEFICIT_SHARE, MAX_DAILY_ENERGY_DELTA);
  } else if (goal === 'muscle') {
    target = tdee + Math.min(MUSCLE_GAIN_SURPLUS, MAX_DAILY_ENERGY_DELTA);
  }

  return roundTo10(Math.max(target, floor));
}
