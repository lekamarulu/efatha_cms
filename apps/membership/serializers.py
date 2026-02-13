from rest_framework import serializers
from .models import (
    Member,
    MemberBranch,
    MemberBranchChurchPosition,
    MemberBranchDepartmentLeadership,
    MemberBranchMinistry,
    MemberEducation,
    MemberOccupation,
)


class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Member
        fields = '__all__'
        read_only_fields = ('id',)


class MemberBranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberBranch
        fields = '__all__'
        read_only_fields = ('id',)


class MemberBranchChurchPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberBranchChurchPosition
        fields = '__all__'
        read_only_fields = ('id',)


class MemberBranchDepartmentLeadershipSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberBranchDepartmentLeadership
        fields = '__all__'
        read_only_fields = ('id',)


class MemberBranchMinistrySerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberBranchMinistry
        fields = '__all__'
        read_only_fields = ('id',)


class MemberEducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberEducation
        fields = '__all__'
        read_only_fields = ('id',)


class MemberOccupationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberOccupation
        fields = '__all__'
        read_only_fields = ('id',)
