import { taskFormSchema } from './taskForm';

describe('task form', () => {
  it('accepts a title with an optional time', () => {
    expect(taskFormSchema.parse({ title: '  Zakupy ', time: '' })).toEqual({ title: 'Zakupy', time: null });
    expect(taskFormSchema.parse({ title: 'Trening', time: '07:30' })).toEqual({ title: 'Trening', time: '07:30' });
  });

  it('rejects empty titles and malformed times with i18n keys', () => {
    const result = taskFormSchema.safeParse({ title: '   ', time: '25:00' });
    expect(result.success).toBe(false);
    if (result.success) return;
    const messages = result.error.issues.map((issue) => issue.message);
    expect(messages).toEqual(expect.arrayContaining(['validation.required', 'validation.time']));
  });

  it('limits the title length', () => {
    expect(taskFormSchema.safeParse({ title: 'x'.repeat(81), time: '' }).success).toBe(false);
  });
});
