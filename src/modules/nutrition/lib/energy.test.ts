import {
  basalMetabolicRate,
  type BodyData,
  dailyCalorieTarget,
  MAX_DAILY_ENERGY_DELTA,
  MIN_DAILY_KCAL,
  totalDailyEnergyExpenditure,
} from './energy';

const man: BodyData = { sex: 'male', ageYears: 30, heightCm: 180, weightKg: 80 };
const woman: BodyData = { sex: 'female', ageYears: 30, heightCm: 165, weightKg: 60 };

describe('energy rules', () => {
  it('computes Mifflin–St Jeor BMR', () => {
    expect(basalMetabolicRate(man)).toBe(1780);
    expect(basalMetabolicRate(woman)).toBeCloseTo(1320.25);
  });

  it('applies the activity multiplier', () => {
    expect(totalDailyEnergyExpenditure(man, 'moderate')).toBeCloseTo(2759);
  });

  it('caps fat-loss deficit at 0.5 kg per week', () => {
    const tdee = totalDailyEnergyExpenditure(man, 'very_active');
    const target = dailyCalorieTarget(man, 'very_active', 'fat_loss');
    expect(tdee - target).toBeLessThanOrEqual(MAX_DAILY_ENERGY_DELTA + 5);
  });

  it('never goes below the hard minimum', () => {
    const small: BodyData = { sex: 'female', ageYears: 60, heightCm: 150, weightKg: 45 };
    expect(dailyCalorieTarget(small, 'sedentary', 'fat_loss')).toBe(MIN_DAILY_KCAL.female);
  });

  it('gives no weight-loss target under 18', () => {
    const teen: BodyData = { ...man, ageYears: 16 };
    expect(dailyCalorieTarget(teen, 'moderate', 'fat_loss')).toBe(
      dailyCalorieTarget(teen, 'moderate', 'fitness'),
    );
  });

  it('adds a modest surplus for muscle gain', () => {
    const maintenance = dailyCalorieTarget(man, 'moderate', 'fitness');
    expect(dailyCalorieTarget(man, 'moderate', 'muscle')).toBe(maintenance + 250);
  });
});
