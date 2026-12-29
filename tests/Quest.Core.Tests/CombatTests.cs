using static Quest.Core.Combat;

namespace Quest.Core.Tests
{
    internal class CombatTests
    {
        [TestCase]
        public void Damage_AtkHigherThanDef()
        {
            int damage = Damage(8, 4);
            Assert.That(damage, Is.EqualTo(4));
        }

        [TestCase]
        public void Damage_AtkEqualDef()
        {
            int damage = Damage(5, 5);
            Assert.That(damage, Is.EqualTo(minDamage));
        }

        [TestCase]
        public void Damage_AtkLowerThanDef()
        {
            int damage = Damage(3, 10);
            Assert.That(damage, Is.EqualTo(minDamage));
        }

        [TestCase]
        public void Damage_ResultEqualsMinDamage()
        {
            int damage = Damage(5, 4);
            Assert.That(damage, Is.EqualTo(minDamage));
        }
    }
}
