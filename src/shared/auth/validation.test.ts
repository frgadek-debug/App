import { credentialsSchema } from './validation';

describe('credentials', () => {
  it('trims e-mail and accepts a long enough password', () => {
    expect(credentialsSchema.parse({ email: ' a@b.pl ', password: '12345678' }).email).toBe('a@b.pl');
  });

  it('reports translated message keys', () => {
    const result = credentialsSchema.safeParse({ email: 'nope', password: 'short' });
    expect(result.success).toBe(false);
    if (result.success) return;
    expect(result.error.issues.map((issue) => issue.message)).toEqual([
      'validation.email',
      'validation.passwordMin',
    ]);
  });
});
