using Quest.Core;

namespace Quest.Core.Tests;

public class HeroTests
{
    [Test]
    public void NewHeroNameStaysAfterCreate()
    {
        string heroName = "hero";
        Hero hero = new(heroName, MaxHp: 10, Attack: 1, Defense: 1);
        Assert.That(hero.Name, Is.EqualTo(heroName));
    }
}
