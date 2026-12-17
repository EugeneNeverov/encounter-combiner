#pragma once

#include "CoreMinimal.h"
#include "UObject/NoExportTypes.h"
#include "unreal_encounter_spec.generated.h"

USTRUCT(BlueprintType)
struct FEncounterModifierSpec
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere, BlueprintReadWrite)
    FString Id;

    UPROPERTY(EditAnywhere, BlueprintReadWrite)
    FString Category;

    UPROPERTY(EditAnywhere, BlueprintReadWrite)
    FString Name;

    UPROPERTY(EditAnywhere, BlueprintReadWrite)
    int32 Cost = 1;
};

UCLASS(BlueprintType)
class UPrimaryDataAsset_EncounterSpec : public UPrimaryDataAsset
{
    GENERATED_BODY()

public:
    UPROPERTY(EditAnywhere, BlueprintReadOnly)
    int32 Seed = 0;

    UPROPERTY(EditAnywhere, BlueprintReadOnly)
    int32 TotalComplexity = 0;

    UPROPERTY(EditAnywhere, BlueprintReadOnly)
    int32 SynergyScore = 0;

    UPROPERTY(EditAnywhere, BlueprintReadOnly)
    TArray<FEncounterModifierSpec> Modifiers;
};
